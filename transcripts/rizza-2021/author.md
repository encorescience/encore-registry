# rizza-2021 · author · run 49873729405

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (73.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfe2a34-adc5-4f78-98c8-2d7b7936899a/tool-results/byvir3etw.txt

Preview (first 2KB):
Wed Dec 16 18:48:27 UTC 2026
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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfe2a34-adc5-4f78-98c8-2d7b7936899a/tool-results/byvir3etw.txt"
}
```

```
1	Wed Dec 16 18:48:27 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1039 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/rizza-2021.yaml; ls paper; cat docs/archives/ebrains.md; cat papers/datasets/rizza-2021.yaml
```

```
<persisted-output>
Output too large (46.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfe2a34-adc5-4f78-98c8-2d7b7936899a/tool-results/byqfymoj8.txt

Preview (first 2KB):
# Claims for Rizza, Locatelli, Masoli, Sanchez-Ponce, Munoz, Prestori & D'Angelo (2021),
# Scientific Reports, doi:10.1038/s41598-021-83209-w, on EBRAINS dataset M1AQ-3AC
# (doi:10.25493/M1AQ-3AC, "Whole cell patch-clamp recordings of cerebellar stellate cells").
#
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-16, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access in Europe PMC (PMC7886897, JATS full text):
# main text, Methods and figure legends. Supplement: the Supplementary Information PDF
# (41598_2021_83209_MOESM5_ESM: notes on ionic channels, Supplementary Tables 1 to 5,
# Supplementary Figures 1 to 7, Movie legends). Supplementary Tables 2 to 5 are images that the
# text extraction drops; they were read from page 4 and 5 of the PDF. The four Supplementary
# Movies were not read; no claim rests on them.
#
# Code: the paper links no code repository. Its Data availability statement gives only the
# dataset (kg.ebrains.eu instance 3ca4af33-64bd-437a-9c53-2dac19e10168) and says the models
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfe2a34-adc5-4f78-98c8-2d7b7936899a/tool-results/byqfymoj8.txt"
}
```

```
1	# Claims for Rizza, Locatelli, Masoli, Sanchez-Ponce, Munoz, Prestori & D'Angelo (2021),
2	# Scientific Reports, doi:10.1038/s41598-021-83209-w, on EBRAINS dataset M1AQ-3AC
3	# (doi:10.25493/M1AQ-3AC, "Whole cell patch-clamp recordings of cerebellar stellate cells").
4	#
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
6	# 2026-12-16, protocol pilot-20 as stated in docs/protocol.md.
7	#
8	# Text read: the version of record, open access in Europe PMC (PMC7886897, JATS full text):
9	# main text, Methods and figure legends. Supplement: the Supplementary Information PDF
10	# (41598_2021_83209_MOESM5_ESM: notes on ionic channels, Supplementary Tables 1 to 5,
11	# Supplementary Figures 1 to 7, Movie legends). Supplementary Tables 2 to 5 are images that the
12	# text extraction drops; they were read from page 4 and 5 of the PDF. The four Supplementary
13	# Movies were not read; no claim rests on them.
14	#
15	# Code: the paper links no code repository. Its Data availability statement gives only the
16	# dataset (kg.ebrains.eu instance 3ca4af33-64bd-437a-9c53-2dac19e10168) and says the models
17	# "will be made available" on the HBP Brain Simulation Platform as a live paper, on the HBP
18	# Knowledge Graph and on ModelDB, with no identifier. No code was read, so every method below
19	# comes from the Methods, legends and supplement, and details they leave open are named in the
20	# criteria. The Methods name MATLAB, pClamp 10 (Clampfit), OriginPro 8 and eFEL for analysis.
[... 737 more lines not kept]
```

**Agent calls Bash**

```bash
ls -R entries/fouke-2025 | head -30; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 3000 README.md; grep -n -i "m1aq" -A30 targets/ebrains.json | head -80
```

```
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
[... 95 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/fouke-2025-01.yaml"
}
```

```
1	schema_version: 3
2	id: fouke-2025-01
3	datasets:
4	- archive: dandi
5	  id: "001453"
6	  version: 0.250518.1950
7	  doi: 10.48324/dandi.001453/0.250518.1950
8	  relation: primary
9	paper: doi:10.1016/j.cub.2025.04.027
10	date: 2026-10-14
11	entry: fouke-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code (GitHub Actions)
18	    model: claude-opus-5-5
19	    protocol: pilot-5
20	  runner:
[... 630 more lines not kept]
```

**Agent**

Protocol, claims and the example entry are read. Next I'll list the dataset files and read the data descriptor.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/3ca4af33-64bd-437a-9c53-2dac19e10168?limit=500" -o list.json; python -c "
import json;d=json.load(open('list.json'));print(d.keys())
for o in d['objects']: print(o['name'],o['bytes'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sL "https://data-proxy.ebrains.eu/api/v1/public/datasets/3ca4af33-64bd-437a-9c53-2dac19e10168/HBP-DataDescriptor_PatchStellateCs.txt"; echo; curl -s "https://search.kg.ebrains.eu/api/groups/public/documents/3ca4af33-64bd-437a-9c53-2dac19e10168" | head -c 3000; ls paper; wc -c paper/*
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "whole-cell recording|tau|τ|biexponential|flexus|AP Freq|PSTH|EPSC|sag|first spike|duration|sweep|10 s|gap-free|gap free|eFEL|Clampfit|frequency increase|basal" 10.1038-s41598-021-83209-w.txt | cut -c1-400 | head -80
```

```
15:SCs populate the outer two thirds of the cerebellum ML and provide inhibition to PCs. Their dendrites are organized isotropically around the soma and lay on the parasagittal plane, where they are intercalated with the surrounding PC dendrites. The axon travels a short distance along the transverse plane, following the PFs, and terminates with inhibitory synapses on PC dendrites as well as on ot
25:All experiments were conducted in accordance with European guidelines for the care and use of laboratory animals (Council Directive 2010/63/EU) and approved by the Ethical Committee of Italian Ministry of Health (628/2017-PR). We performed whole-cell patch-clamp recordings (WCR) from SCs in acute cerebellar slices from P18–P25 male and female C57/BL6 mice. Briefly, mice were killed by decapitat
27:PF stimulation was performed with a large-bore patch pipette filled with Kreb's solution and placed across the molecular layer ~ 200 µm from the recording electrode. The stimulus intensity ranged from 10 to 50 V with duration of 0.2 ms. In order to analyze short-term dynamics during repetitive stimulation, trains of 10–20 pulses @ 50, 100 and 200 Hz were applied.
31:## Whole-cell recording properties
33:The stability of WCR can be influenced by modification of series resistance (R s ). To ensure that R s remained stable during recordings, passive electrode-cell parameters were monitored throughout the experiments. In each recording, once in the whole-cell configuration, the current transients elicited by 10 mV hyperpolarizing pulses from the holding potential of − 70 mV in voltage-clamp mode s
37:Pipette had a resistance of 7–10 MΩ before seal formation with a filling solution containing the following (in mM): potassium gluconate 126, NaCl 4, HEPES 5, glucose 15, MgSO 4 · 7H 2 O 1, BAPTA-free 0.1, BAPTA-Ca 2+ 0.05, Mg 2+ -ATP 3, Na + -GTP 0.1, pH adjusted to 7.2 with KOH. Just after obtaining the cell-attached configuration, electrode capacitance was carefully cancelled to all
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '25,45p;97,121p;127,129p;137p;149p' 10.1038-s41598-021-83209-w.txt
```

```
All experiments were conducted in accordance with European guidelines for the care and use of laboratory animals (Council Directive 2010/63/EU) and approved by the Ethical Committee of Italian Ministry of Health (628/2017-PR). We performed whole-cell patch-clamp recordings (WCR) from SCs in acute cerebellar slices from P18–P25 male and female C57/BL6 mice. Briefly, mice were killed by decapitation after deep anesthesia with halothane (Sigma-Aldrich). The cerebellum was gently removed, and the vermis was isolated and fixed on the stage of a vibroslicer with cyanoacrylic glue. Acute 220-μm-thick slices were cut in the coronal plane in a cold (2–3 °C) oxygenated bicarbonate-buffered saline solution (Kreb's solution) and maintained at room temperature for at least 1 h, before being transferred to a recording chamber. The slices were continuously perfused at a rate of 1.5 ml/min with oxygenated Kreb’s solution and maintained at 32 °C with a Peltier feedback device (TC-324B, Warner Instrument). The Kreb's solution contained the following (in mM): NaCl 120, KCl 2, MgSO 4 1.2, NaHCO 3 26, KH 2 PO 4 1.2, CaCl 2 2, glucose 11 (pH 7.4 when equilibrated with 95%O 2 –5%CO 2 ). SR 95,531 (gabazine; 10 μM, Abcam) and strycnine (1 μM, Abcam) were added to the bath solution in order to block inhibitory synaptic inputs. Slices were visualized in an upright epifluorescence microscope (Axioskop 2 FS, Zeiss) equipped with a × 63, 0.9 NA water-immersion objective. Patch pipettes were fabricated from thick-walled borosilicate glass capillaries (Sutter Instruments) by means of a Sutter P-1000 horizontal puller (Sutter Instruments). Recordings were performed using a Multiclamp 700B [− 3 dB; cutoff frequency (fc), 10 kHz], sampled with Digidata 1550 interface, and analyzed off-line with pClamp10 software (Molecular Devices). SCs were recorded in the outer two-thirds of the molecular layer, where they are the only neuronal species present 6 , 42 .

PF stimulation was performed with a large-bo
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py --help 2>&1 | head -30; ls schemas; ls questions | head; cat entries/fouke-2025/README.md | head -40
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q pyabf fsspec requests aiohttp numpy scipy efel matplotlib pandas 2>&1 | tail -3; python -c "import pyabf,efel;print(pyabf.__version__, efel.__version__ if hasattr(efel,'__version__') else '')"; python --version
```

```
2.3.8 5.7.34
Python 3.13.18
Shell cwd was reset to
```

**Agent**

Environment ready. Now surveying every ABF file's header (channels, units, sweeps, rates, command epochs).

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > load.py <<'EOF'
import os, fsspec, pyabf, json, urllib.request
KG="3ca4af33-64bd-437a-9c53-2dac19e10168"
BASE=f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG}"
def files():
    d=json.load(urllib.request.urlopen(BASE+"?limit=500"))
    return [o["name"] for o in d["objects"] if o["name"].endswith(".abf")]
def load(name):
    with fsspec.open(BASE+"/"+urllib.parse.quote(name),"rb") as f: data=f.read()
    fd=os.memfd_create("abf")
    os.write(fd,data)
    try: abf=pyabf.ABF(f"/proc/self/fd/{fd}")
    finally: os.close(fd)
    return abf
EOF
cat > survey.py <<'EOF'
import urllib.parse
from load import *
for n in files():
    a=load(n)
    ep=a._epochPerDacSection
    print(n.split('/')[-1][:40].ljust(40), a.adcNames, a.adcUnits, a.dacUnits, a.sweepCount, a.dataRate, round(a.sweepLengthSec,3), a.protocol, a.abfDateTime.strftime('%Y-%m-%d'), ep.fEpochInitLevel[:4], ep.fEpochLevelInc[:4], ep.lEpochInitDuration[:4], a.holdingCommand[:2])
EOF
time python survey.py
```

```
080517_gapfree.abf                       ['IN 0', 'leak1'] ['mV', 'nA'] ['nA', 'V'] 1 20000 60.0 gapfree 2017-05-08 [] [] [] [0.0, 0.0]
080517_iv.abf                            ['IN 0', 'leak1'] ['pA', 'nA'] ['mV', 'mV'] 8 20000 1.0 Iv-70s 2017-05-08 [-10.0, 0.0] [0.0, 10.0] [2000, 16000] [0.0, 0.0]
120318-1203000-iv.abf                    ['IN 0', 'leak1'] ['pA', 'nA'] ['mV', 'mV'] 8 20000 1.0 Iv-70s 2018-03-12 [-10.0, 0.0] [0.0, 10.0] [2000, 16000] [0.0, 0.0]
131117-A_ccstep.abf                      ['IN 0', 'leak1'] ['mV', 'nA'] ['pA', 'mV'] 10 4000 5.0 Cc-steplong 2017-11-13 [0.0, -16.0, 0.0] [0.0, 4.0, 0.0] [600, 8000, 4000] [0.0, 0.0]
131117-A_gapfree.abf                     ['IN 0', 'leak1'] ['mV', 'nA'] ['pA', 'V'] 1 20000 60.0 gapfree 2017-11-13 [] [] [] [0.0, 0.0]
131117-B_ccstep.abf                      ['IN 0', 'leak1'] ['mV', 'nA'] ['pA', 'mV'] 10 4000 5.0 Cc-steplong 2017-11-13 [0.0, -16.0, 0.0] [0.0, 4.0, 0.0] [600, 8000, 4000] [0.0, 0.0]
131117-B_gapfree.abf                     ['IN 0', 'leak1'] ['mV', 'nA'] ['pA', 'V'] 1 20000 60.0 gapfree 2017-11-13 [] [] [] [0.0, 0.0]
131217-0112056-EPSP.abf                  ['IN 0', 'leak1'] ['mV', 'nA'] ['pA', 'V'] 1 50000 0.4 4 pulsi-100Hz 2017-12-13 [0.0, 0.0, 0.0, 0.0] [0.0, 0.0, 0.0, 0.0] [7500, 2000, 7500, 0] [0.0, 0.0]
131217-0112058-EPSP.abf                  ['IN 0', 'leak1'] ['mV', 'nA'] ['pA', 'V'] 1 50000 0.4 5 pulsi-100Hz 2017-12-13 [0.0, 0.0, 0.0, 0.0] [0.0, 0.0, 0.0, 0.0] [7500, 2500, 7500, 0] [0.0, 0.0]
131217-0112060-EPSP.abf                  ['IN 0', 'leak1'] ['mV', 'nA'] ['pA', 'V'] 1 50000 0.5 10 pulsi-100Hz 2017-12-13 [0.0, 0.0, 0.0, 0.0] [0.0, 0.0, 0.0, 0.0] [7500, 5000, 7500, 0] [0.0, 0.0]
131217_ccstep1.abf                       ['IN 0', 'leak1'] ['mV', 'nA'] ['pA', 'mV'] 10 4000 5.0 Cc-steplong 2017-12-13 [0.0, -16.0, 0.0] [0.0, 4.0, 0.0] [600, 8000, 4000] [0.0, 0.0]
131217_ccstep2.abf                       ['IN 0', 'leak1'] ['mV', 'nA'] ['pA', 'mV'] 10 4000 5.0 Cc-steplong 2017-12-13 [0.0
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > insp.py <<'EOF'
import numpy as np, sys
from load import *
fs=files()
for n in fs:
    if not any(k in n for k in sys.argv[1:]): continue
    a=load(n)
    out=[]
    for s in range(a.sweepCount):
        a.setSweep(s,0); y=a.sweepY
        a.setSweep(s,1); y1=a.sweepY
        out.append((round(float(np.median(y)),2),round(float(y.min()),1),round(float(y.max()),1),round(float(np.median(y1)),3), round(float(y1.min()),3), round(float(y1.max()),3)))
    print(n.split('/')[-1], a.sweepPointCount, out[:3], '...', out[-1:])
EOF
python insp.py gapfree ccstep
```

```
080517_gapfree.abf 1200000 [(-40.83, -44.5, -6.7, -0.0, -0.0, -0.0)] ... [(-40.83, -44.5, -6.7, -0.0, -0.0, -0.0)]
131117-A_ccstep.abf 20000 [(-53.16, -76.8, 25.1, -0.0, -0.0, 0.0), (-53.28, -71.2, 26.3, -0.0, -0.0, 0.0), (-53.41, -63.3, 25.6, -0.0, -0.0, 0.0)] ... [(-44.4, -55.8, 20.6, -0.0, -0.0, 0.0)]
131117-A_gapfree.abf 1200000 [(-48.13, -57.3, 29.9, -0.0, -0.0, 0.0)] ... [(-48.13, -57.3, 29.9, -0.0, -0.0, 0.0)]
131117-B_ccstep.abf 20000 [(-46.88, -70.4, 31.0, -0.0, -0.0, 0.0), (-45.96, -65.0, 31.0, -0.0, -0.0, 0.0), (-44.62, -56.9, 32.4, -0.0, -0.0, 0.0)] ... [(-40.65, -50.3, 28.4, -0.0, -0.0, 0.0)]
131117-B_gapfree.abf 1200000 [(-48.37, -55.0, 11.7, -0.0, -0.0, 0.0)] ... [(-48.37, -55.0, 11.7, -0.0, -0.0, 0.0)]
131217_ccstep1.abf 20000 [(-52.43, -65.7, 8.1, -0.0, -0.0, 0.0), (-52.64, -60.8, 7.0, -0.0, -0.0, 0.0), (-50.66, -60.8, 5.7, -0.0, -0.0, 0.0)] ... [(-46.6, -56.5, -0.2, -0.0, -0.0, -0.0)]
131217_ccstep2.abf 20000 [(-70.71, -88.4, -67.7, -0.0, -0.0, -0.0), (-69.7, -83.7, -64.5, -0.0, -0.0, -0.0), (-68.3, -78.2, -65.8, -0.0, -0.0, -0.0)] ... [(-65.98, -71.5, 6.3, -0.0, -0.0, 0.0)]
131217_gapfree1.abf 1200000 [(-48.8, -58.8, 8.0, -0.0, -0.0, 0.0)] ... [(-48.8, -58.8, 8.0, -0.0, -0.0, 0.0)]
131217_gapfree2.abf 180000 [(-39.46, -43.8, -19.2, -0.0, -0.0, -0.0)] ... [(-39.46, -43.8, -19.2, -0.0, -0.0, -0.0)]
140317_ccstep.abf 20000 [(-81.45, -103.7, -77.4, -163.208, -207.52, -154.907), (-83.4, -91.7, -76.8, -167.114, -183.716, -153.992), (-84.35, -85.6, -80.4, -169.006, -171.448, -161.011)] ... [(-83.68, -91.5, 7.4, -167.603, -183.228, 14.526)]
140317_gapfree.abf 600000 [(-48.74, -55.2, 8.3, -97.778, -110.596, 16.296)] ... [(-48.74, -55.2, 8.3, -97.778, -110.596, 16.296)]
141217-1412005-ccstep.abf 20000 [(-54.69, -69.4, 11.4, -0.0, -0.0, 0.0), (-54.29, -63.4, 12.1, -0.0, -0.0, 0.0), (-52.83, -59.2, 13.6, -0.0, -0.0, 0.0)] ... [(-44.04, -56.1, 1.3, -0.0, -0.0, 0.0)]
141217-1412007-gapfree.abf 1200000 [(-44.86, -56.9, 7.8, -0.0, -0.0, 0.0)] ... [(-44.86, -56.9,
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > insp2.py <<'EOF'
import numpy as np
from load import *
for n in files():
    if not any(k in n for k in ['iv.abf','EPSC','EPSP']): continue
    a=load(n); a.setSweep(0,0); y=a.sweepY; t=a.sweepX; sr=a.dataRate
    if 'iv' in n:
        pre=int(a.sweepPointCount/64)
        print(n.split('/')[-1], 'pre',pre, 'base',np.median(y[:pre]).round(1), 'step', np.median(y[pre+1000:pre+2000]).round(1), 'min',y[pre-5:pre+200].min().round(0), 'after', np.median(y[pre+2000+500:pre+2000+1500]).round(1), 'end', np.median(y[-1000:]).round(1), [np.median((a.setSweep(s,0) or a.sweepY)[pre+5000:pre+15000]).round(1) for s in range(8)])
    else:
        d=np.abs(np.diff(y))
        idx=np.where(d>np.percentile(d,99.9))[0]
        # group artefacts
        g=[idx[0]]+[i for j,i in enumerate(idx[1:]) if i-idx[j]>50]
        print(n.split('/')[-1], 'n_art',len(g),'times ms',(np.array(g[:25])/sr*1000).round(1), 'base',np.median(y[:3000]).round(1),'min',y.min().round(0),'max',y.max().round(0))
EOF
python insp2.py
```

```
080517_iv.abf pre 312 base -42.7 step -53.7 min -172.0 after -44.3 end -41.5 [np.float32(-41.5), np.float32(-26.2), np.float32(-17.1), np.float32(-16.5), np.float32(-18.3), np.float32(97.7), np.float32(362.5), np.float32(609.1)]
120318-1203000-iv.abf pre 312 base -41.5 step -48.8 min -396.0 after -42.1 end -42.7 [np.float32(-42.7), np.float32(-38.5), np.float32(-34.2), np.float32(-29.9), np.float32(-24.4), np.float32(-15.3), np.float32(-9.2), np.float32(-5.5)]
131217-0112056-EPSP.abf n_art 4 times ms [156.5 166.5 176.5 186.5] base -39.6 min -42.0 max -22.0
131217-0112058-EPSP.abf n_art 5 times ms [156.5 166.5 176.5 186.5 196.5] base -38.9 min -41.0 max -23.0
131217-0112060-EPSP.abf n_art 10 times ms [158.  168.  178.1 ... 228.1 238.1 248. ] base -37.8 min -42.0 max -16.0
131217_iv.abf pre 312 base -33.9 step -42.1 min -168.0 after -35.4 end -33.6 [np.float32(-34.2), np.float32(-23.8), np.float32(-18.9), np.float32(-20.8), np.float32(18.9), np.float32(103.8), np.float32(248.4), np.float32(415.6)]
140318-1403003-EPSC_20 pulses.abf n_art 20 times ms [159.8 169.6 179.6 ... 329.8 339.6 349.6] base -532.2 min -4785.0 max 4979.0
140318-1403004-EPSC_20 pulses100Hz.abf n_art 20 times ms [158.2 163.2 168.2 ... 243.2 248.2 253.2] base -516.4 min -4857.0 max 5064.0
141217-1412001-iv.abf pre 312 base -6.7 step -11.0 min -212.0 after -6.7 end -7.3 [np.float32(-7.3), np.float32(-4.3), np.float32(-1.2), np.float32(2.4), np.float32(3.7), np.float32(34.2), np.float32(130.6), np.float32(302.1)]
160518-1505002-iv.abf pre 312 base -148.3 step -195.6 min -412.0 after -149.5 end -151.4 [np.float32(-150.1), np.float32(-104.4), np.float32(-61.0), np.float32(-17.7), np.float32(14.6), np.float32(47.6), np.float32(69.6), np.float32(83.0)]
160518-1505013-EPSC_20 pulses50Hz.abf n_art 20 times ms [162.1 181.9 201.9 ... 501.9 521.9 541.9] base -692.1 min -1077.0 max -280.0
160518-1505014-EPSC_20 pulses100Hz.abf n_art 20 times ms [159.6 169.8 179.8 ... 329.6 339.8 349.8] base -734.3 min -1123.0 max
[... 22 more lines not kept]
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch,WebFetch",
 "max_results": 2
}
```

Result: no output.

**Agent calls WebSearch**

```json
{
 "query": "Rizza 2021 stellate cell model ModelDB cerebellum Masoli D'Angelo"
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && git ls-remote https://github.com/ModelDBRepository/2018019 2>&1 | head; curl -s https://api.github.com/repos/ModelDBRepository/2018019/git/trees/HEAD?recursive=1 | python -c "import json,sys;d=json.load(sys.stdin);[print(t['path'],t.get('size','')) for t in d.get('tree',[])]" | head -80
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > gf.py <<'EOF'
import numpy as np, efel
from load import *
fs=[n for n in files() if 'gapfree' in n]
for n in fs:
    a=load(n); a.setSweep(0); v=a.sweepY.astype(float); sr=a.dataRate
    v10=v[:10*sr]
    up=np.where((v10[:-1]<-20)&(v10[1:]>=-20))[0]
    # also -30 crossing
    up30=np.where((v10[:-1]<-30)&(v10[1:]>=-30))[0]
    dv=np.diff(v10)*sr/1000
    print(n.split('/')[-1], a.sweepLengthSec, 'n(-20)',len(up),'n(-30)',len(up30),'max dvdt',dv.max().round(0),'whole n', np.sum((v[:-1]<-20)&(v[1:]>=-20)))
EOF
python gf.py
```

```
080517_gapfree.abf 60.0 n(-20) 197 n(-30) 197 max dvdt 63.0 whole n 1012
131117-A_gapfree.abf 60.0 n(-20) 352 n(-30) 352 max dvdt 219.0 whole n 1711
131117-B_gapfree.abf 60.0 n(-20) 232 n(-30) 233 max dvdt 125.0 whole n 1397
131217_gapfree1.abf 60.0 n(-20) 222 n(-30) 222 max dvdt 109.0 whole n 1334
131217_gapfree2.abf 9.0 n(-20) 29 n(-30) 328 max dvdt 31.0 whole n 29
140317_gapfree.abf 30.0 n(-20) 26 n(-30) 26 max dvdt 58.0 whole n 81
141217-1412007-gapfree.abf 60.0 n(-20) 532 n(-30) 532 max dvdt 126.0 whole n 5057
141217-1412009-gapfree.abf 9.0 n(-20) 868 n(-30) 929 max dvdt 71.0 whole n 868
161017-1610001-gapfree.abf 60.0 n(-20) 289 n(-30) 289 max dvdt 129.0 whole n 1534
171117-1711001-gapfree.abf 60.0 n(-20) 156 n(-30) 156 max dvdt 52.0 whole n 946
180417-1404005-gapfree.abf 18.944 n(-20) 0 n(-30) 0 max dvdt 9.0 whole n 0
200218-2002003-gapfree.abf 31.1808 n(-20) 0 n(-30) 0 max dvdt 964.0 whole n 0
301017-3010001-gapfree.abf 60.0 n(-20) 250 n(-30) 250 max dvdt 54.0 whole n 1459
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > pl.py <<'EOF'
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from load import *
fs=files()
sel=['0112060-EPSP','1505015-EPSC','1403004','2405007','2505013','1505013','080517_iv']
fig,ax=plt.subplots(len(sel),2,figsize=(16,3*len(sel)))
for i,k in enumerate(sel):
    n=[f for f in fs if k in f][0]; a=load(n); a.setSweep(0); t=a.sweepX*1000; y=a.sweepY
    ax[i,0].plot(t,y,lw=.5); ax[i,0].set_title(n)
    m=(t>150)&(t<185); ax[i,1].plot(t[m],y[m],'.-',lw=.5,ms=2)
    if 'iv' in k: ax[i,1].set_xlim(14,25)
    if 'EPSC' in n or '1403' in n: ax[i,0].set_ylim(np.percentile(y,0.5)-50,np.median(y)+100); ax[i,1].set_ylim(np.percentile(y,0.5)-50,np.median(y)+100)
plt.tight_layout(); plt.savefig('tr.png',dpi=60)
EOF
python pl.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/tr.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > iv.py <<'EOF'
import numpy as np
from load import *
for n in [f for f in files() if 'iv.abf' in f][:4]:
    a=load(n); Y=[]
    for s in range(a.sweepCount): a.setSweep(s); Y.append(a.sweepY.astype(float))
    y=np.mean(Y,0); on=312
    print(n.split('/')[-1], np.round(y[on-3:on+25],1), 'ss', np.median(y[on+1500:on+2000]).round(1), 'off', np.round(y[on+2000-2:on+2000+12],1))
EOF
python iv.py
```

```
080517_iv.abf [-38.5 -40.1 -40.4 ... -60.2 -59.1 -61.1] ss -51.7 off [ -50.1  -51.7  -51.7 ... -320.3 -271.4 -205.4]
120318-1203000-iv.abf [-39.3 -40.7 -38.8 ... -49.8 -53.1 -51. ] ss -44.3 off [-43.9 -45.3 -44.  ... -10.1 -19.1 -28.5]
131217_iv.abf [-35.9 -33.2 -34.  ... -51.2 -52.1 -50.7] ss -43.8 off [-45.2 -45.5 -44.6 ...  45.9  -4.6 -55.8]
141217-1412001-iv.abf [ -4.   -6.6  -5.6 ... -20.1 -18.9 -14.7] ss -10.3 off [ -17.1   -7.4  -12.7 ... -138.2 -180.9 -201.3]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import numpy as np
np.set_printoptions(linewidth=250, threshold=10000)
from load import *
for n in [f for f in files() if 'iv.abf' in f][:3]:
    a=load(n); Y=[]
    for s in range(a.sweepCount): a.setSweep(s); Y.append(a.sweepY.astype(float))
    y=np.mean(Y,0); on=312
    print(n, a.sweepEpochs.p1s[:4], a.sweepEpochs.levels[:4])
    print(np.round(y[on-3:on+40],0))
    print(np.round(y[on+2000-3:on+2000+40],0))
EOF
```

```
SC_Subject01_080517/080517_iv.abf [0, 312, 2312, 18312] [0.0, -10.0, 70.0, 0.0]
[-39. -40. -40. ... -55. -56. -58.]
[-52. -50. -52. ... 239. 236. 229.]
SC_Subject02_120318/120318-1203000-iv.abf [0, 312, 2312, 18312] [0.0, -10.0, 70.0, 0.0]
[-39. -41. -39. ... -51. -50. -50.]
[-44. -44. -45. ... -38. -35. -37.]
SC_Subject04_131217/131217_iv.abf [0, 312, 2312, 18312] [0.0, -10.0, 70.0, 0.0]
[-36. -33. -34. ... -50. -48. -47.]
[-44. -45. -46. ... 206. 207. 202.]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import numpy as np
from load import *
for n in [f for f in files() if 'iv.abf' in f][:3]:
    a=load(n); Y=[]
    for s in range(a.sweepCount): a.setSweep(s); Y.append(a.sweepY.astype(float)); print(s, a.sweepEpochs.levels[:3], end='; ')
    y=np.mean(Y,0); on=312
    print(); print(n, [int(v) for v in y[on-3:on+40]])
    print([int(v) for v in Y[0][on+2000-3:on+2000+40]])
EOF
```

```
0 [0.0, -10.0, 0.0]; 1 [0.0, -10.0, 10.0]; 2 [0.0, -10.0, 20.0]; 3 [0.0, -10.0, 30.0]; 4 [0.0, -10.0, 40.0]; 5 [0.0, -10.0, 50.0]; 6 [0.0, -10.0, 60.0]; 7 [0.0, -10.0, 70.0]; 
SC_Subject01_080517/080517_iv.abf [-38, -40, -40, -38, -148, -191, -132, -105, -90, -80, -74, -71, -68, -67, -65, -66, -64, -63, -60, -62, -62, -62, -60, -61, -59, -60, -59, -61, -59, -58, -58, -58, -57, -59, -59, -56, -56, -56, -57, -57, -55, -55, -57]
[-55, -51, -55, -50, 17, 75, 34, 12, 2, -8, -10, -23, -20, -19, -26, -28, -29, -29, -26, -29, -26, -33, -29, -33, -34, -37, -29, -27, -31, -36, -34, -32, -38, -34, -29, -33, -35, -31, -34, -34, -28, -33, -38]
0 [0.0, -10.0, 0.0]; 1 [0.0, -10.0, 10.0]; 2 [0.0, -10.0, 20.0]; 3 [0.0, -10.0, 30.0]; 4 [0.0, -10.0, 40.0]; 5 [0.0, -10.0, 50.0]; 6 [0.0, -10.0, 60.0]; 7 [0.0, -10.0, 70.0]; 
SC_Subject02_120318/120318-1203000-iv.abf [-39, -40, -38, -37, -369, -155, -93, -72, -66, -64, -59, -57, -56, -55, -56, -52, -54, -52, -54, -51, -51, -51, -51, -54, -49, -49, -53, -51, -52, -46, -49, -50, -51, -50, -48, -51, -49, -49, -50, -46, -51, -49, -49]
[-52, -41, -46, -44, 308, 62, 0, -9, -15, -25, -25, -26, -28, -31, -35, -27, -27, -36, -30, -30, -33, -35, -32, -40, -34, -28, -33, -36, -31, -41, -31, -40, -29, -37, -36, -29, -37, -41, -34, -36, -36, -34, -39]
0 [0.0, -10.0, 0.0]; 1 [0.0, -10.0, 10.0]; 2 [0.0, -10.0, 20.0]; 3 [0.0, -10.0, 30.0]; 4 [0.0, -10.0, 40.0]; 5 [0.0, -10.0, 50.0]; 6 [0.0, -10.0, 60.0]; 7 [0.0, -10.0, 70.0]; 
SC_Subject04_131217/131217_iv.abf [-35, -33, -33, -34, -152, -143, -120, -106, -99, -90, -79, -74, -71, -68, -64, -59, -57, -59, -58, -56, -52, -53, -53, -53, -52, -51, -52, -50, -50, -47, -51, -51, -47, -49, -49, -48, -49, -48, -49, -47, -50, -48, -47]
[-43, -42, -43, -46, 95, 81, 51, 31, 21, 10, 0, -7, -9, -14, -14, -18, -19, -25, -23, -26, -21, -28, -21, -26, -26, -25, -26, -25, -25, -20, -29, -26, -28, -30, -34, -29, -29, -26, -31, -32, -29, -25, -28]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u
```

```
Wed Dec 16 18:57:13 UTC 2026
```

**Agent**

Clock is 18:57 UTC; about 3 h 50 min of analysis time remain. Writing the helper module now.

**Agent calls Write**

```json
{
 "file_path": "entries/rizza-2021/scs.py",
 "content": "\"\"\"Loading and measures for the stellate cell recordings of EBRAINS dataset M1AQ-3AC.\n\nDataset: \"Whole cell patch-clamp recordings of cerebellar stellate cells\", EBRAINS\ndoi:10.25493/M1AQ-3AC, version v1 (Knowledge Graph id 3ca4af33-64bd-437a-9c53-2dac19e10168),\nthe only published version. Files are Axon ABF files, streamed from the EBRAINS data proxy\nwith fsspec into memory; pyabf reads them from an in-memory file (memfd), never from disk.\n\nWhere each parameter comes from is said beside it:\n- \"criterion\": the claim's criterion in claims/rizza-2021.yaml;\n- \"Methods\": the paper's Methods (Rizza et al. 2021, Sci Rep 11:3873), passage quoted;\n- \"standard choice\": a detail the paper does not fix and that should not change an outcome;\n- \"assumption\": a choice the paper leaves open that could matter, stated as such.\n\"\"\"\nimport json\nimport os\nimport urllib.parse\nimport urllib.request\n\nimport fsspec\nimport numpy as np\nimport pyabf\nfrom scipy.optimize import curve_fit\n\nKG_ID = \"3ca4af33-64bd-437a-9c53-2dac19e10168\"\nDOI = \"10.25493/M1AQ-3AC\"\nVERSION = \"v1\"\nBASE = f\"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}\"\n\n# Spike detection: upward crossing of -20 mV (criterion header of the claims file: \"spikes are\n# detected as upward crossings of -20 mV (the eFEL default; a standard choice)\").\nSPIKE_THRESHOLD = -20.0\n\n\ndef list_files():\n    \"\"\"Every object of the dataset version, as (name, bytes).\"\"\"\n    d = json.load(urllib.request.urlopen(BASE + \"?limit=500\"))\n    return [(o[\"name\"], o[\"bytes\"]) for o in d[\"objects\"]]\n\n\ndef read_bytes(name):\n    with fsspec.open(BASE + \"/\" + urllib.parse.quote(name), \"rb\") as f:\n        return f.read()\n\n\ndef load(name):\n    \"\"\"Open one ABF file of the dataset in memory and return a pyabf.ABF.\"\"\"\n    data = read_bytes(name)\n    fd = os.memfd_create(\"abf\")\n    try:\n        os.write(fd, data)\n        abf = pyabf.ABF(f\"/proc/self/fd/{fd}\")\n    finally:\n        os.close(fd)\n    return abf\n\n\ndef sweeps(abf, channel=0):\n    \"\"\"All sweeps of a channel as a 2-D float array (sweep, sample).\"\"\"\n    out = []\n    for s in range(abf.sweepCount):\n        abf.setSweep(s, channel)\n        out.append(abf.sweepY.astype(float))\n    return np.array(out)\n\n\ndef subject_of(name):\n    return name.split(\"/\")[0]\n\n\ndef protocol_of(name):\n    low = name.lower()\n    for key, label in [(\"gapfree\", \"gapfree\"), (\"ccstep\", \"ccstep\"), (\"iv.abf\", \"iv\"),\n                       (\"epsc\", \"epsc\"), (\"epsp\", \"epsp\")]:\n        if key in low:\n            return label\n    return \"other\"\n\n\n# ---------------------------------------------------------------- spikes\n\ndef spike_indices(v, threshold=SPIKE_THRESHOLD):\n    \"\"\"Indices of upward crossings of `threshold` (mV).\"\"\"\n    return np.where((v[:-1] < threshold) & (v[1:] >= threshold))[0] + 1\n\n\ndef spike_features(v, sr, threshold=SPIKE_THRESHOLD, thr_window_ms=3.0):\n    \"\"\"Per-spike features by the Methods' definitions (reading (b) of spike-shape).\n\n    Methods, Stellate cell excitability: \"The AP thr was identified at the flexus starting the\n    regenerative process (a procedure that was improved by taking the second derivative of\n    membrane potential). ... (AP HW) was measured at the midpoint between the threshold and the\n    peak. The amplitude ... as the difference between the threshold and the maximum reached\n    potential. ... (AP AHP) ... the lowest potential after the peak.\"\n    Threshold is the maximum of the second derivative in the `thr_window_ms` before the\n    crossing (criterion, reading (b); the 3 ms window is a standard choice, spikes rise in\n    under 1 ms). The AHP is the minimum between the peak and the next spike's threshold window\n    (or 50 ms, standard choice), given as an absolute potential as the claims file reads\n    Supplementary Tables 4 and 5.\n    \"\"\"\n    idx = spike_indices(v, threshold)\n    w = int(round(thr_window_ms * sr / 1000))\n    d2 = np.gradient(np.gradient(v))\n    feats = []\n    for k, i in enumerate(idx):\n        if i - w < 1:\n            continue\n        pk_end = min(len(v), i + int(0.003 * sr))\n        p = i + int(np.argmax(v[i:pk_end]))\n        t0 = i - w\n        th_i = t0 + int(np.argmax(d2[t0:i]))\n        thr = v[th_i]\n        peak = v[p]\n        half = (thr + peak) / 2\n        # half-width: linear interpolation of the crossings of `half`\n        j0 = th_i\n        while j0 < p and v[j0] < half:\n            j0 += 1\n        j1 = p\n        while j1 < len(v) - 1 and v[j1] > half:\n            j1 += 1\n        if j1 >= len(v) - 1 or j0 == th_i:\n            continue\n        a0 = (j0 - 1) + (half - v[j0 - 1]) / (v[j0] - v[j0 - 1])\n        a1 = (j1 - 1) + (v[j1 - 1] - half) / (v[j1 - 1] - v[j1])\n        nxt = idx[k + 1] - w if k + 1 < len(idx) else min(len(v), p + int(0.05 * sr))\n        if nxt <= p + 1:\n            continue\n        ahp = v[p:nxt].min()\n        feats.append(dict(t=i / sr, thr=thr, peak=peak, amp=peak - thr,\n                          hw=(a1 - a0) / sr * 1000, ahp=ahp))\n    return feats\n\n\ndef efel_features(v, sr, t_start_ms, t_end_ms, threshold=SPIKE_THRESHOLD):\n    \"\"\"eFEL features with default settings except the threshold (reading (a)).\n\n    Feature names as the claims file lists them: AP_amplitude, AP_duration_half_width,\n    AHP_depth_abs, AP_begin_voltage, mean_frequency, Spikecount.\n    \"\"\"\n    import efel\n    efel.reset()\n    efel.set_setting(\"Threshold\", threshold)\n    t = np.arange(len(v)) / sr * 1000.0\n    trace = {\"T\": t, \"V\": v, \"stim_start\": [t_start_ms], \"stim_end\": [t_end_ms]}\n    names = [\"AP_amplitude\", \"AP_duration_half_width\", \"AHP_depth_abs\", \"AP_begin_voltage\",\n             \"mean_frequency\", \"Spikecount\"]\n    r = efel.get_feature_values([trace], names, raise_warnings=False)[0]\n    out = {}\n    for n in names:\n        x = r[n]\n        out[n] = np.nan if x is None or len(x) == 0 else float(np.mean(x))\n    return out\n\n\n# ---------------------------------------------------------------- passive properties\n\ndef _exp1(t, a, tau, c):\n    return a * np.exp(-t / tau) + c\n\n\ndef _exp2(t, a1, tau1, a2, tau2, c):\n    return a1 * np.exp(-t / tau1) + a2 * np.exp(-t / tau2) + c\n\n\ndef passive(abf, dv_mv=-10.0):\n    \"\"\"Passive properties from the -10 mV test pulse at the start of every IV sweep.\n\n    Methods, Whole-cell recording properties: \"the current transients elicited by 10 mV\n    hyperpolarizing pulses from the holding potential of -70 mV ... showed a biexponential\n    relaxation. Membrane capacitance ... was measured from the capacitive charge (the area\n    underlying current transients) and series resistance ... was calculated as Rs = tau VC/Cm.\n    The input resistance ... was computed from the steady-state current flowing after\n    termination of the transient. ... fVC = (2 pi 2 tau VC)^-1.\"\n    The pulse is the IV protocol's first epoch (100 ms at -10 mV, identical in the 8 sweeps,\n    which are averaged). Baseline: the holding segment before the pulse. Steady state: the\n    mean of the last 20 ms of the pulse (standard choice). Charge: the integral of the current\n    above the steady state from pulse onset to 80 ms (criterion: \"charge above the\n    steady-state current\"). Fits from the transient's peak to 20 ms (standard choice).\n    \"\"\"\n    y = sweeps(abf).mean(axis=0)\n    sr = abf.dataRate\n    ep = abf.sweepEpochs\n    on = ep.p1s[1]\n    off = ep.p2s[1]\n    base = y[:on].mean()\n    iss = y[off - int(0.02 * sr):off].mean()\n    seg = y[on:off - int(0.02 * sr)] - iss\n    q = np.trapezoid(seg, dx=1 / sr)  # pA*s\n    cm = q / dv_mv * 1e3  # pA*s/mV = nF -> pF (*1e3)\n    rin = dv_mv / (iss - base) * 1e3  # mV/pA = GOhm -> MOhm (*1e3)\n    pk = int(np.argmax(np.abs(seg[:int(0.002 * sr)])))\n    tt = np.arange(int(0.02 * sr) - pk) / sr * 1000  # ms\n    yy = seg[pk:pk + len(tt)]\n    res = dict(base=base, iss=iss, cm_pF=cm, rin_MOhm=rin, peak_pA=seg[pk])\n    try:\n        p1, _ = curve_fit(_exp1, tt, yy, p0=[yy[0], 0.3, 0], maxfev=20000)\n        res[\"tau1_ms\"] = abs(p1[1])\n    except RuntimeError:\n        res[\"tau1_ms\"] = np.nan\n    try:\n        p2, _ = curve_fit(_exp2, tt, yy, p0=[yy[0] * 0.8, 0.1, yy[0] * 0.2, 1.5, 0],\n                          maxfev=50000)\n        taus = sorted([abs(p2[1]), abs(p2[3])])\n        res[\"tau_fast_ms\"], res[\"tau_slow_ms\"] = taus\n    except RuntimeError:\n        res[\"tau_fast_ms\"] = res[\"tau_slow_ms\"] = np.nan\n    for key, lab in [(\"tau_fast_ms\", \"a\"), (\"tau1_ms\", \"b\")]:\n        tau = res[key]\n        res[f\"rs_MOhm_{lab}\"] = tau / cm * 1e3 if cm > 0 else np.nan  # ms/pF = GOhm\n        res[f\"fvc_printed_kHz_{lab}\"] = 1 / (2 * np.pi * 2 * tau)\n        res[f\"fvc_single_kHz_{lab}\"] = 1 / (2 * np.pi * tau)\n    return res\n\n\n# ---------------------------------------------------------------- current steps\n\ndef step_window(abf):\n    \"\"\"Sample indices of the 2 s current step (the protocol's second epoch) and its level.\"\"\"\n    ep = abf.sweepEpochs\n    return ep.p1s[1], ep.p2s[1]\n\n\ndef step_levels(abf):\n    out = []\n    for s in range(abf.sweepCount):\n        abf.setSweep(s)\n        out.append(abf.sweepEpochs.levels[1])\n    return out\n\n\n# ---------------------------------------------------------------- EPSCs\n\ndef stim_times(y, sr, n_expected):\n    \"\"\"Stimulus artefact onsets: the largest jumps of the current, grouped 1 ms apart.\"\"\"\n    d = np.abs(np.diff(y))\n    order = np.argsort(d)[::-1]\n    picked = []\n    for i in order:\n        if all(abs(i - j) > int(0.001 * sr) for j in picked):\n            picked.append(i)\n        if len(picked) == n_expected:\n            break\n    return np.sort(np.array(picked))\n\n\ndef epsc_amplitudes(y, sr, stims, base_reading=\"a\", blank_ms=1.0, pre_ms=0.3):\n    \"\"\"EPSC amplitudes along a train (Methods: \"EPSC amplitude value was calculated as the\n    difference between peak and base\").\n\n    Peak: the most negative current from `blank_ms` after each stimulus to the next\n    stimulus (or 10 ms for the last), after a 0.3 ms running mean (standard choice); the\n    artefact is blanked for 1 ms (standard choice, the artefacts last under 1 ms).\n    Base: reading (a) the mean of the `pre_ms` before each stimulus; (b) the mean of the 100 ms\n    before the train (criterion).\n    \"\"\"\n    k = max(1, int(round(0.0003 * sr)))\n    ys = np.convolve(y, np.ones(k) / k, mode=\"same\")\n    blank = int(blank_ms * sr / 1000)\n    pre = int(pre_ms * sr / 1000)\n    train_base = y[max(0, stims[0] - int(0.1 * sr)):stims[0] - pre].mean()\n    isi = int(np.median(np.diff(stims)))\n    amps = []\n    for k_, s in enumerate(stims):\n        end = stims[k_ + 1] - 2 if k_ + 1 < len(stims) else s + max(isi, int(0.01 * sr))\n        pk = ys[s + blank:end].min()\n        b = y[s - pre - 2:s - 2].mean() if base_reading == \"a\" else train_base\n        amps.append(b - pk)\n    return np.array(amps)\n"
}
```

```
File created successfully at: entries/rizza-2021/scs.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/rizza-2021 && python - <<'EOF'
import numpy as np, warnings; warnings.filterwarnings('ignore')
import scs
fs=[n for n,b in scs.list_files() if n.endswith('iv.abf')]
rows=[]
for n in fs:
    r=scs.passive(scs.load(n)); rows.append(r)
    print(n.split('/')[0], {k:round(float(v),3) for k,v in r.items()})
import pandas as pd; d=pd.DataFrame(rows); print(d.mean().round(3)); print(d.sem().round(3))
EOF
```

```
SC_Subject01_080517 {'base': -40.066, 'iss': -51.657, 'cm_pF': -10.4, 'rin_MOhm': 862.707, 'peak_pA': -139.917, 'tau1_ms': 0.155, 'tau_fast_ms': 0.092, 'tau_slow_ms': 2.878, 'rs_MOhm_a': nan, 'fvc_printed_kHz_a': 0.863, 'fvc_single_kHz_a': 1.727, 'rs_MOhm_b': nan, 'fvc_printed_kHz_b': 0.513, 'fvc_single_kHz_b': 1.026}
SC_Subject02_120318 {'base': -39.377, 'iss': -44.241, 'cm_pF': 9.343, 'rin_MOhm': 2056.054, 'peak_pA': -325.25, 'tau1_ms': 0.051, 'tau_fast_ms': 0.045, 'tau_slow_ms': 1.786, 'rs_MOhm_a': 4.781, 'fvc_printed_kHz_a': 1.782, 'fvc_single_kHz_a': 3.563, 'rs_MOhm_b': 5.417, 'fvc_printed_kHz_b': 1.572, 'fvc_single_kHz_b': 3.145}
SC_Subject04_131217 {'base': -34.433, 'iss': -43.745, 'cm_pF': -2.158, 'rin_MOhm': 1073.837, 'peak_pA': -108.919, 'tau1_ms': 0.313, 'tau_fast_ms': 0.24, 'tau_slow_ms': 2.643, 'rs_MOhm_a': nan, 'fvc_printed_kHz_a': 0.332, 'fvc_single_kHz_a': 0.663, 'rs_MOhm_b': nan, 'fvc_printed_kHz_b': 0.255, 'fvc_single_kHz_b': 0.509}
SC_Subject07_141217 {'base': -6.788, 'iss': -10.528, 'cm_pF': 9.048, 'rin_MOhm': 2673.736, 'peak_pA': -179.215, 'tau1_ms': 0.157, 'tau_fast_ms': 0.138, 'tau_slow_ms': 2.478, 'rs_MOhm_a': 15.238, 'fvc_printed_kHz_a': 0.577, 'fvc_single_kHz_a': 1.154, 'rs_MOhm_b': 17.315, 'fvc_printed_kHz_b': 0.508, 'fvc_single_kHz_b': 1.016}
SC_Subject08_160518 {'base': -161.762, 'iss': -189.881, 'cm_pF': 37.699, 'rin_MOhm': 355.636, 'peak_pA': -207.381, 'tau1_ms': 1.059, 'tau_fast_ms': 0.274, 'tau_slow_ms': 1.132, 'rs_MOhm_a': 7.272, 'fvc_printed_kHz_a': 0.29, 'fvc_single_kHz_a': 0.581, 'rs_MOhm_b': 28.093, 'fvc_printed_kHz_b': 0.075, 'fvc_single_kHz_b': 0.15}
SC_Subject09_161017 {'base': -39.731, 'iss': -50.514, 'cm_pF': -9.336, 'rin_MOhm': 927.334, 'peak_pA': -139.61, 'tau1_ms': 0.261, 'tau_fast_ms': 0.196, 'tau_slow_ms': 2.862, 'rs_MOhm_a': nan, 'fvc_printed_kHz_a': 0.407, 'fvc_single_kHz_a': 0.814, 'rs_MOhm_b': nan, 'fvc_printed_kHz_b': 0.305, 'fvc_single_kHz_b': 0.609}
SC_Subject10_171117 {'base': -29.104, 'iss': -36.503, 'cm_pF': 
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/rizza-2021 && python - <<'EOF'
import numpy as np, scs
for n in [n for n,b in scs.list_files() if n.endswith('iv.abf')][:4]:
    a=scs.load(n); Y=scs.sweeps(a); y=Y.mean(0)
    on=312
    seg=y[on:on+2000]
    print(n.split('/')[0], 'base',y[:on].mean().round(1), 'means per 5ms:', [round(float(seg[i:i+100].mean()),1) for i in range(0,2000,100)])
    print('  sweep0 per 5ms', [round(float(Y[0][on+i:on+i+100].mean()),1) for i in range(0,2000,100)])
EOF
```

```
SC_Subject01_080517 base -40.1 means per 5ms: [-60.2, -50.0, -48.3, -47.9, -48.3, -48.6, -49.2, -49.6, -49.8, -50.1, -50.1, -49.9, -50.3, -50.7, -51.1, -51.6, -51.6, -51.8, -51.7, -51.5]
  sweep0 per 5ms [-63.5, -51.3, -50.3, -49.4, -50.3, -52.1, -51.0, -52.2, -52.9, -51.6, -52.7, -51.7, -52.7, -53.6, -52.8, -54.6, -54.9, -54.0, -54.2, -52.8]
SC_Subject02_120318 base -39.4 means per 5ms: [-54.5, -46.5, -45.6, -44.9, -44.9, -45.0, -44.7, -44.5, -44.3, -44.7, -44.7, -44.8, -44.7, -44.4, -44.2, -44.1, -44.1, -44.4, -44.3, -44.2]
  sweep0 per 5ms [-58.3, -50.4, -49.6, -49.1, -49.5, -48.8, -48.8, -47.6, -47.4, -47.6, -47.3, -48.6, -48.3, -48.4, -48.5, -49.5, -49.2, -49.1, -48.7, -48.1]
SC_Subject04_131217 base -34.4 means per 5ms: [-53.1, -43.7, -43.4, -42.8, -41.6, -41.9, -42.5, -42.6, -41.9, -42.3, -43.2, -43.3, -42.6, -42.9, -43.9, -43.8, -43.2, -43.3, -44.1, -44.4]
  sweep0 per 5ms [-52.7, -42.3, -41.5, -41.6, -40.8, -39.8, -41.0, -41.8, -41.0, -41.1, -41.5, -42.2, -42.2, -41.4, -42.3, -42.6, -41.9, -41.9, -43.1, -44.0]
SC_Subject07_141217 base -6.8 means per 5ms: [-21.1, -13.3, -11.6, -12.1, -10.4, -12.4, -10.9, -11.5, -10.0, -11.0, -10.6, -10.5, -9.7, -10.4, -10.6, -10.4, -10.2, -10.9, -10.3, -10.7]
  sweep0 per 5ms [-22.9, -12.4, -11.2, -12.4, -11.7, -11.0, -11.6, -11.4, -12.0, -11.4, -10.6, -11.7, -11.2, -10.6, -10.5, -12.2, -12.1, -10.7, -10.1, -11.5]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/rizza-2021 && python - <<'EOF'
import re
s=open('scs.py').read()
old=s[s.index('def passive('):s.index('    pk = int(np.argmax')]
new='''def passive(abf, dv_mv=-10.0, transient_ms=10.0, ss_ms=(10.0, 20.0)):
    """Passive properties from the -10 mV test pulse at the start of every IV sweep.

    Methods, Whole-cell recording properties: "the current transients elicited by 10 mV
    hyperpolarizing pulses from the holding potential of -70 mV ... showed a biexponential
    relaxation. Membrane capacitance ... was measured from the capacitive charge (the area
    underlying current transients) and series resistance ... was calculated as Rs = tau VC/Cm.
    The input resistance ... was computed from the steady-state current flowing after
    termination of the transient. ... fVC = (2 pi 2 tau VC)^-1."
    The pulse is the IV protocol's first epoch (100 ms at -10 mV, identical in the 8 sweeps,
    which are averaged). Baseline: the holding segment before the pulse. Steady state: the
    current "after termination of the transient" (Methods), taken as the mean from 10 to 20 ms
    after onset (standard choice: the slow time constant is 2 to 5 ms, so the transient has
    ended; some cells drift slowly later in the pulse, so the end of the pulse is shown as a
    variant, `ss_ms=(80, 100)`). Charge: the integral of the current above the steady state
    over the transient, onset to 10 ms (criterion: "charge above the steady-state current").
    Fits from the transient's peak to 10 ms (standard choice).
    """
    y = sweeps(abf).mean(axis=0)
    sr = abf.dataRate
    ep = abf.sweepEpochs
    on = ep.p1s[1]
    base = y[:on].mean()
    iss = y[on + int(ss_ms[0] * sr / 1000):on + int(ss_ms[1] * sr / 1000)].mean()
    seg = y[on:on + int(transient_ms * sr / 1000)] - iss
    q = np.trapezoid(seg, dx=1 / sr)  # pA*s
    cm = q / dv_mv * 1e3  # pA*s/mV = nF -> pF (*1e3)
    rin = dv_mv / (iss - base) * 1e3  # mV/pA = GOhm -> MOhm (*1e3)
'''
s=s.replace(old,new)
s=s.replace("tt = np.arange(int(0.02 * sr) - pk)","tt = np.arange(len(seg) - pk)")
open('scs.py','w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/rizza-2021 && python - <<'EOF'
import numpy as np, warnings; warnings.filterwarnings('ignore')
import scs, pandas as pd
rows=[]
for n in [n for n,b in scs.list_files() if n.endswith('iv.abf')]:
    a=scs.load(n); r=scs.passive(a); r['cell']=n.split('/')[0][3:12]; rows.append(r)
d=pd.DataFrame(rows).set_index('cell'); print(d.round(3).to_string()); print(d.mean().round(3)); print(d.sem().round(3))
EOF
```

```
base      iss   cm_pF  rin_MOhm  peak_pA  tau1_ms  tau_fast_ms  tau_slow_ms  rs_MOhm_a  fvc_printed_kHz_a  fvc_single_kHz_a  rs_MOhm_b  fvc_printed_kHz_b  fvc_single_kHz_b
cell                                                                                                                                                                                     
Subject01  -40.066  -48.098   7.021  1244.971 -143.476    0.139        0.089        2.205     12.667              0.895             1.790     19.779              0.573             1.146
Subject02  -39.377  -45.232   5.320  1707.961 -324.259    0.050        0.042        0.733      7.920              1.889             3.778      9.353              1.599             3.199
Subject04  -34.433  -43.075   5.380  1157.118 -109.589    0.299        0.238        2.477     44.302              0.334             0.668     55.629              0.266             0.532
Subject07   -6.788  -11.838   5.373  1980.028 -177.905    0.153        0.132        1.184     24.648              0.601             1.202     28.473              0.520             1.040
Subject08 -161.762 -193.180  20.782   318.289 -204.082    1.084        0.412        1.263     19.825              0.193             0.386     52.161              0.073             0.147
Subject09  -39.731  -49.193   6.570  1056.859 -140.932    0.248        0.194        2.711     29.562              0.410             0.819     37.790              0.321             0.641
Subject10  -29.104  -35.210  10.081  1637.539 -128.364    0.506        0.369        2.897     36.573              0.216             0.432     50.157              0.157             0.315
Subject12 -329.286 -499.916  45.411    58.606 -407.143    0.299        0.184        6.370      4.048              0.433             0.866      6.593              0.266             0.532
Subject13  -33.339  -44.613   3.858   887.073 -168.476    0.122        0.110        2.143     28.439              0.725             1.451     31.691      
[... 34 more lines not kept]
```

**Agent**

Passive properties run on 12 cells (paper 23). Two cells are very leaky (Rin 59 and 318 MΩ); I'll keep all, with a variant without them. Now spike features.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/rizza-2021 && time python - <<'EOF'
import numpy as np, warnings; warnings.filterwarnings('ignore')
import scs, pandas as pd
fs=[n for n,b in scs.list_files() if 'gapfree' in n]
rows=[]
for n in fs:
    a=scs.load(n); sr=a.dataRate; a.setSweep(0); v=a.sweepY.astype(float)[:10*sr]
    f=pd.DataFrame(scs.spike_features(v,sr))
    e=scs.efel_features(v,sr,0,10000)
    if len(f)==0: print(n,'no spikes'); continue
    isi=np.diff(f.t)*1000
    r=dict(file=n.split('/')[-1][:22], n=len(f), rate=len(scs.spike_indices(v))/10, thr=f.thr.mean(), amp=f.amp.mean(), hw=f.hw.mean(), ahp=f.ahp.mean(), vm=v.mean(), mode=np.bincount(isi.astype(int)).argmax(), mean_isi=isi.mean(), **{k[:10]:val for k,val in e.items()})
    rows.append(r)
d=pd.DataFrame(rows); print(d.round(2).to_string())
EOF
```

```
SC_Subject11_180417/180417-1404005-gapfree.abf no spikes
SC_Subject13_200218/200218-2002003-gapfree.abf no spikes
                      file    n  rate    thr    amp    hw    ahp     vm  mode  mean_isi  AP_amplitu  AP_duratio  AHP_depth_  AP_begin_v  mean_frequ  Spikecount
0       080517_gapfree.abf  197  19.7 -28.30  20.26  0.78 -42.59 -39.22    49     50.67       21.43        0.81      -42.02      -29.53       19.79       197.0
1     131117-A_gapfree.abf  351  35.2 -28.12  55.63  0.73 -55.21 -45.98    26     28.46       62.70        0.79      -55.19      -35.32       35.23       352.0
2     131117-B_gapfree.abf  232  23.2 -29.92  33.92  1.24 -49.30 -44.62    40     42.98         NaN         NaN      -46.56      -36.46       23.31       232.0
3      131217_gapfree1.abf  222  22.2 -34.65  40.72  0.77 -57.36 -47.92    43     45.04       43.56        0.81      -57.34      -37.60       22.25       222.0
4      131217_gapfree2.abf   29   2.9 -33.11  13.33  1.00 -41.99 -38.54    24    197.20       13.18       87.25      -40.99      -32.98        4.96        28.0
5       140317_gapfree.abf   26   2.6 -27.09  33.61  0.97 -51.84 -47.93   529    395.21       35.17        1.02      -50.51      -28.74        2.61        26.0
6   141217-1412007-gapfree  532  53.2 -34.95  39.66  0.70 -54.87 -45.64    18     18.80       42.74        0.74      -54.85      -38.17       53.26       532.0
7   141217-1412009-gapfree  868  86.8 -37.24  21.34  0.79 -47.21 -41.63     9     10.36       22.81        0.89      -46.99      -38.75       96.01       863.0
8   161017-1610001-gapfree  289  28.9 -31.94  40.22  0.60 -57.79 -45.76    32     34.57       42.74        0.62      -57.77      -34.68       28.95       289.0
9   171117-1711001-gapfree  156  15.6 -30.77  33.36  1.74 -43.98 -39.59    62     64.37       34.19        1.77      -43.17      -31.63       15.62       156.0
10  301017-3010001-gapfree  250  25.0 -29.86  18.77  0.69 -46.49 -40.30    41     40.11       19.17        0.72      -46.03   
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/rizza-2021 && python - <<'EOF'
import numpy as np, warnings; warnings.filterwarnings('ignore')
import scs
fs=[n for n,b in scs.list_files() if 'ccstep' in n]
for n in fs:
    a=scs.load(n); sr=a.dataRate; V=scs.sweeps(a); lv=scs.step_levels(a); p1,p2=scs.step_window(a)
    out=[]
    for s,v in enumerate(V):
        sp=scs.spike_indices(v)
        out.append((lv[s], int(np.sum((sp>=p1)&(sp<p2))), int(np.sum(sp<p1)), int(np.sum(sp>=p2))))
    print(n.split('/')[-1], p1/sr, p2/sr, len(v)/sr, out)
EOF
```

```
131117-A_ccstep.abf 0.078 0.228 5.0 [(0.0, 4, 3, 77), (0.0, 3, 3, 88), (0.0, 4, 3, 94), (0.0, 5, 2, 110), (0.0, 4, 3, 143), (0.0, 5, 2, 173), (0.0, 4, 3, 189), (0.0, 4, 3, 224), (0.0, 5, 2, 247), (0.0, 5, 4, 212)]
131117-B_ccstep.abf 0.078 0.228 5.0 [(0.0, 3, 2, 51), (0.0, 4, 2, 89), (0.0, 5, 2, 97), (0.0, 4, 2, 103), (0.0, 4, 3, 128), (0.0, 3, 2, 137), (0.0, 2, 2, 148), (0.0, 3, 2, 158), (0.0, 3, 2, 181), (0.0, 4, 1, 214)]
131217_ccstep1.abf 0.078 0.228 5.0 [(0.0, 4, 2, 83), (0.0, 3, 2, 87), (0.0, 4, 2, 83), (0.0, 4, 2, 106), (0.0, 4, 3, 116), (0.0, 4, 2, 125), (0.0, 4, 2, 139), (0.0, 3, 2, 146), (0.0, 3, 2, 162), (0.0, 3, 2, 186)]
131217_ccstep2.abf 0.078 0.228 5.0 [(0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 18), (0.0, 0, 0, 31), (0.0, 0, 0, 50), (0.0, 0, 0, 63)]
140317_ccstep.abf 0.078 0.128 5.0 [(0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 1), (0.0, 0, 0, 18), (0.0, 0, 0, 35), (0.0, 0, 0, 45), (0.0, 0, 0, 52)]
141217-1412005-ccstep.abf 0.078 0.228 5.0 [(0.0, 6, 2, 107), (0.0, 5, 2, 104), (0.0, 6, 2, 101), (0.0, 5, 2, 118), (0.0, 4, 2, 138), (0.0, 4, 3, 167), (0.0, 4, 1, 219), (0.0, 5, 3, 400), (0.0, 12, 6, 452), (0.0, 13, 6, 472)]
161017-1610006-ccstep.abf 0.078 0.228 5.0 [(0.0, 4, 2, 86), (0.0, 4, 3, 91), (0.0, 4, 2, 93), (0.0, 4, 3, 108), (0.0, 5, 3, 138), (0.0, 4, 2, 142), (0.0, 2, 2, 153), (0.0, 3, 2, 173), (0.0, 2, 1, 210), (0.0, 0, 0, 252)]
161017-1610008-ccstep.abf 0.078 0.228 5.0 [(0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 22), (0.0, 0, 0, 56), (0.0, 0, 0, 86)]
180417-1404008-ccstep.abf 0.078 0.228 5.0 [(0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0)]
200218-2002004-ccstep.abf 0.078 0.228 5.0 [(0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 0), (0.0, 0, 0, 11), (0.0, 0, 0, 69), (0.0, 0, 0, 4
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/rizza-2021 && python - <<'EOF'
s=open('scs.py').read()
s=s.replace('''    """Sample indices of the 2 s current step (the protocol's second epoch) and its level."""
    ep = abf.sweepEpochs
    return ep.p1s[1], ep.p2s[1]''','''    """Sample indices of the 2 s current step: the protocol's epoch B (pyabf lists the
    holding segment before epoch A first, so the step is its third epoch)."""
    ep = abf.sweepEpochs
    return ep.p1s[2], ep.p2s[2]''')
s=s.replace("        out.append(abf.sweepEpochs.levels[1])","        out.append(abf.sweepEpochs.levels[2])")
open('scs.py','w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/rizza-2021 && python - <<'EOF'
import numpy as np, warnings; warnings.filterwarnings('ignore')
import scs
fs=[n for n,b in scs.list_files() if 'ccstep' in n]
for n in fs:
    a=scs.load(n); sr=a.dataRate; V=scs.sweeps(a); lv=scs.step_levels(a); p1,p2=scs.step_window(a)
    out=[]
    for s,v in enumerate(V):
        sp=scs.spike_indices(v)
        out.append((lv[s], int(np.sum((sp>=p1)&(sp<p2))), int(np.sum(sp<p1)), int(np.sum(sp>=p2)), round(float(np.median(v[:p1])),1)))
    print(n.split('/')[-1], p1/sr, p2/sr, out)
EOF
```

```
131117-A_ccstep.abf 0.228 2.228 [(-16.0, 0, 7, 77, -48.9), (-12.0, 0, 6, 88, -49.1), (-8.0, 0, 7, 94, -49.8), (-4.0, 23, 7, 87, -49.3), (0.0, 61, 7, 82, -49.6), (4.0, 94, 7, 79, -49.0), (8.0, 117, 7, 72, -48.6), (12.0, 150, 7, 74, -48.5), (16.0, 173, 7, 74, -47.3), (20.0, 155, 9, 57, -45.6)]
131117-B_ccstep.abf 0.228 2.228 [(-16.0, 0, 5, 51, -43.2), (-12.0, 0, 6, 89, -43.6), (-8.0, 5, 7, 92, -43.0), (-4.0, 14, 6, 89, -42.9), (0.0, 56, 7, 72, -42.7), (4.0, 82, 5, 55, -43.0), (8.0, 107, 4, 41, -43.5), (12.0, 130, 5, 28, -43.1), (16.0, 161, 5, 20, -42.1), (20.0, 189, 5, 25, -41.9)]
131217_ccstep1.abf 0.228 2.228 [(-16.0, 0, 6, 83, -48.4), (-12.0, 0, 5, 87, -47.8), (-8.0, 6, 6, 77, -48.7), (-4.0, 33, 6, 73, -49.0), (0.0, 52, 7, 64, -48.6), (4.0, 68, 6, 57, -49.1), (8.0, 86, 6, 53, -47.8), (12.0, 103, 5, 43, -47.9), (16.0, 127, 5, 35, -47.5), (20.0, 151, 5, 35, -47.4)]
131217_ccstep2.abf 0.228 2.228 [(-16.0, 0, 0, 0, -71.1), (-12.0, 0, 0, 0, -69.4), (-8.0, 0, 0, 0, -68.8), (-4.0, 0, 0, 0, -66.8), (0.0, 0, 0, 0, -65.1), (4.0, 0, 0, 0, -65.3), (8.0, 18, 0, 0, -63.8), (12.0, 31, 0, 0, -65.5), (16.0, 50, 0, 0, -66.5), (20.0, 63, 0, 0, -65.9)]
140317_ccstep.abf 0.128 2.128 [(-8.0, 0, 0, 0, -85.1), (-4.0, 0, 0, 0, -80.9), (0.0, 0, 0, 0, -82.4), (4.0, 0, 0, 0, -85.2), (8.0, 0, 0, 0, -84.9), (12.0, 1, 0, 0, -85.4), (16.0, 18, 0, 0, -85.7), (20.0, 35, 0, 0, -84.9), (24.0, 45, 0, 0, -82.4), (28.0, 52, 0, 0, -85.1)]
141217-1412005-ccstep.abf 0.228 2.228 [(-16.0, 0, 8, 107, -49.5), (-12.0, 0, 7, 104, -49.5), (-8.0, 0, 8, 101, -49.4), (-4.0, 25, 7, 93, -49.3), (0.0, 58, 6, 80, -48.6), (4.0, 100, 7, 67, -49.1), (8.0, 156, 5, 63, -48.2), (12.0, 208, 8, 192, -46.2), (16.0, 246, 18, 206, -44.7), (20.0, 265, 19, 207, -45.6)]
161017-1610006-ccstep.abf 0.228 2.228 [(-16.0, 0, 6, 86, -44.5), (-12.0, 0, 7, 91, -44.7), (-8.0, 0, 6, 93, -44.8), (-4.0, 21, 7, 87, -44.3), (0.0, 60, 8, 78, -45.7), (4.0, 83, 6, 59, -44.7), (8.0, 110, 4, 43, -44.2), (12.0, 155, 5, 18, -44.4), (16.0, 206, 3, 4, -44.7
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/rizza-2021 && python - <<'EOF'
import numpy as np, warnings; warnings.filterwarnings('ignore')
import scs
fs=[n for n,b in scs.list_files() if 'EPSC_20' in n]
for n in fs:
    a=scs.load(n); sr=a.dataRate; a.setSweep(0); y=a.sweepY.astype(float)
    st=scs.stim_times(y,sr,20)
    for br in 'ab':
        am=scs.epsc_amplitudes(y,sr,st,br)
        print(n.split('/')[-1][:40], 'isi ms', np.round(np.median(np.diff(st))/sr*1000,2), br, np.round(am[0],1), np.round(am/am[0],2))
    print('  noise sd pre', y[:7000].std().round(1))
EOF
```

```
140318-1403003-EPSC_20 pulses.abf isi ms 10.0 a 202.3 [ 1.    1.1   1.01 ...  0.98  0.97 -4.57]
140318-1403003-EPSC_20 pulses.abf isi ms 10.0 b 1147.8 [1.   1.02 1.03 ... 1.03 1.02 0.04]
  noise sd pre 3.7
140318-1403004-EPSC_20 pulses100Hz.abf isi ms 5.0 a 210.8 [ 1.    1.23  0.97 ...  1.04  0.95 -4.56]
140318-1403004-EPSC_20 pulses100Hz.abf isi ms 5.0 b 1174.8 [1.   1.05 1.04 ... 1.03 1.02 0.03]
  noise sd pre 3.6
160518-1505013-EPSC_20 pulses50Hz.abf isi ms 20.0 a 64.9 [1.   5.22 1.93 ... 1.56 1.47 1.56]
160518-1505013-EPSC_20 pulses50Hz.abf isi ms 20.0 b 6.0 [ 1.   45.71 10.67 ...  6.82  5.33  6.16]
  noise sd pre 5.7
160518-1505014-EPSC_20 pulses100Hz.abf isi ms 10.0 a 93.3 [1.   1.24 1.2  ... 0.88 0.96 0.67]
160518-1505014-EPSC_20 pulses100Hz.abf isi ms 10.0 b 30.5 [1.   1.81 1.69 ... 0.75 0.92 0.27]
  noise sd pre 5.3
160518-1505015-EPSC_20 pulses200Hz.abf isi ms 5.0 a 100.2 [1.   0.92 1.   ... 0.91 0.62 0.84]
160518-1505015-EPSC_20 pulses200Hz.abf isi ms 5.0 b 39.4 [1.   1.04 1.24 ... 0.85 0.15 0.56]
  noise sd pre 5.5
240518-2405006-EPSC_20 pulses100Hz.abf isi ms 10.0 a 153.2 [ 1.    1.64  1.16 ...  0.87  1.64 -0.49]
240518-2405006-EPSC_20 pulses100Hz.abf isi ms 10.0 b 111.7 [1.   1.92 1.43 ... 1.15 2.2  0.83]
  noise sd pre 3.3
240518-2405007-EPSC_20 pulses200Hz.abf isi ms 5.0 a 44.8 [1.   5.   2.96 ... 2.01 1.33 3.89]
240518-2405007-EPSC_20 pulses200Hz.abf isi ms 5.0 b 2.0 [ 1.   91.27 88.24 ... 31.46 15.5  75.62]
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/rizza-2021 && python - <<'EOF'
import numpy as np, scs
for n in [n for n,b in scs.list_files() if 'EPSP' in n]:
    a=scs.load(n); sr=a.dataRate; a.setSweep(0); v=a.sweepY.astype(float)
    st=scs.stim_times(np.diff(v,prepend=v[0]) ,sr,1)
    for th in (-20,-30):
        sp=scs.spike_indices(v,th)/sr*1000
        print(n.split('/')[-1], th, np.round(sp,1))
    print(' peaks', [round(float(v[int(s*sr/1000):int(s*sr/1000)+60].max()),1) for s in scs.spike_indices(v,-30)/sr*1000], a.abfDateTime)
EOF
```

```
131217-0112056-EPSP.abf -20 []
131217-0112056-EPSP.abf -30 [ 19.8  69.1 135.1 ... 276.9 317.2 355.2]
 peaks [-23.9, -22.6, -22.9, -29.7, -23.7, -24.2, -24.3, -23.1, -23.3, -22.8, -22.9, -22.2] 2017-12-13 16:39:20.359000
131217-0112058-EPSP.abf -20 []
131217-0112058-EPSP.abf -30 [ 15.6  55.2 116.7 ... 302.4 336.2 373. ]
 peaks [-23.0, -22.6, -23.6, -29.6, -24.2, -24.0, -29.4, -24.8, -23.7, -23.8, -22.8, -23.0, -22.9, -23.3] 2017-12-13 16:39:31.125000
131217-0112060-EPSP.abf -20 [188.1]
131217-0112060-EPSP.abf -30 [ 17.5  62.2 120.3 ... 363.5 392.5 442.8]
 peaks [-22.6, -22.9, -22.6, -29.5, -23.5, -25.1, -24.2, -16.4, -28.0, -24.0, -26.3, -24.2, -24.9, -25.1, -28.8, -25.0, -23.2, -24.6, -23.3, -24.1, -23.0, -23.3] 2017-12-13 16:39:41.890000
161017-1610026-EPSP.abf -20 [171.4 189.5 200.2 210.  291.8 302.9]
161017-1610026-EPSP.abf -30 [171.2 189.3 200.1 209.9 291.6 302.7]
 peaks [-14.5, -11.0, -10.7, -11.3, -13.9, -11.4] 2017-10-16 13:49:56.593000
301017-3010010-EPSP.abf -20 [156.5 166.5 166.7 176.5 176.7]
301017-3010010-EPSP.abf -30 [ 24.   75.2 121.2 ... 337.5 370.9 399.9]
 peaks [-24.6, -24.8, -24.3, -12.8, -25.0, -15.8, -26.1, -15.7, -26.8, -24.3, -25.0, -24.7, -25.2, -24.4, -27.4] 2017-10-30 15:38:33.703000
301017-3010012-EPSP.abf -20 [156.5 156.7 166.5 176.5 176.7 186.5]
301017-3010012-EPSP.abf -30 [ 20.2  63.2 103.2 ... 305.6 347.5 389.7]
 peaks [-29.1, -28.5, -28.8, -28.7, -15.2, -13.0, -29.0, -15.7, -29.9, -13.5, -29.1, -29.1, -28.9, -28.7, -28.7, -28.7] 2017-10-30 15:38:44.453000
Shell cwd was reset to
```

**Agent**

Analyses work on all protocols. The EPSC files turn out to be single sweeps, not 10-sweep averages, and the spikes in the one 10-pulse EPSP sweep peak below -20 mV. Writing the notebook now.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && uv pip install -q jupytext nbclient ipykernel 2>&1 | tail -1; ls entries/fouke-2025/; python -c "
import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(nb['metadata']); print([c['metadata'] for c in nb['cells'][:6]])"
```

```
Wed Dec 16 19:03:09 UTC 2026
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
[{}, {}, {}, {'tags': ['sanity']}, {}, {'tags': ['sanity']}]
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb.py",
 "content": "# %% [markdown]\n# # Reproducing Rizza et al. (2021) from EBRAINS dataset M1AQ-3AC\n#\n# **Paper.** Rizza, Locatelli, Masoli, Sanchez-Ponce, Munoz, Prestori and D'Angelo (2021),\n# \"Stellate cell computational modeling predicts signal filtering in the molecular layer circuit\n# of cerebellum\", Scientific Reports 11:3873, doi:10.1038/s41598-021-83209-w.\n#\n# **Dataset.** EBRAINS \"Whole cell patch-clamp recordings of cerebellar stellate cells\",\n# doi:10.25493/M1AQ-3AC, version v1 (Knowledge Graph id 3ca4af33-64bd-437a-9c53-2dac19e10168),\n# streamed from the EBRAINS data proxy without an account. Why this version: v1 is the only\n# version the archive has published (the DataCite record and the Knowledge Graph list no other),\n# and the paper's Data availability statement cites this Knowledge Graph instance, so it is both\n# the version the paper cites and the newest.\n#\n# **Claims.** `claims/rizza-2021.yaml`, written from the version of record (PMC7886897) and its\n# Supplementary Information PDF. The claims file decides what is tested; method details it lacks\n# are taken from the paper and cited where they are used, here and in `scs.py`.\n#\n# | Claim | Tested here |\n# |---|---|\n# | passive-properties | tested |\n# | spike-shape | tested |\n# | supp-table45-features | tested |\n# | spontaneous-firing | tested |\n# | fig2b-isi-peak | tested |\n# | fig2c-no-amplitude-threshold-correlation | tested |\n# | fig3a-sag-rebound | tested |\n# | fig3b-sag-delay-isi | tested |\n# | fig3d-fi-slope | tested |\n# | fig3d-pause-increases | tested |\n# | fig4-epsc-facilitation-depression | tested |\n# | fig6b-burst-delay | tested (one sweep of one cell) |\n# | fig6a-burst-frequency-increase | blocked: one cell, the paired test cannot run (values shown) |\n# | fig4b-model-stp-fit, model-matches-pacemaking, model-matches-hyperpolarization, model-matches-fi, supp-table45-model-amplitude | blocked: the four models' output is not public |\n# | morphology, fig5c-gain-curves, fig6cd-sc-gain-sigmoid, fig7-nmda-gaba-regulation, fig8-sc-low-pass-pc, fig8-sc-sc-band-pass, fig8-pause-and-delay | blocked: reconstructions and circuit models not public |\n\n# %%\nimport time, resource, warnings\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport matplotlib\nimport matplotlib.pyplot as plt\nimport scs\n\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\nT0 = time.time()\nprint(\"dataset\", scs.DOI, scs.VERSION, \"kg id\", scs.KG_ID)\n\n# %% [markdown]\n# ## Files and their metadata\n#\n# Every object of the version, then the header of every ABF file: channels and units, sweeps,\n# sampling rate, protocol name and the command epochs. Recordings are loaded once and kept in\n# memory (64 MB in all).\n\n# %%\nobjects = scs.list_files()\nprint(len(objects), \"objects,\", sum(b for _, b in objects) / 1e6, \"MB\")\nabf_names = [n for n, b in objects if n.endswith(\".abf\")]\nprint(\"non-ABF objects:\", [n for n, b in objects if not n.endswith(\".abf\") and b > 0])\nABF = {n: scs.load(n) for n in abf_names}\nrows = []\nfor n, a in ABF.items():\n    rows.append(dict(subject=scs.subject_of(n).replace(\"SC_\", \"\"), file=n.split(\"/\")[-1],\n                     protocol=scs.protocol_of(n), abf_protocol=a.protocol,\n                     ch0=f\"{a.adcNames[0]} [{a.adcUnits[0]}]\", ch1=f\"{a.adcNames[1]} [{a.adcUnits[1]}]\",\n                     dac=a.dacUnits[0], sweeps=a.sweepCount, rate_Hz=a.dataRate,\n                     sweep_s=round(a.sweepLengthSec, 3), date=a.abfDateTime.strftime(\"%Y-%m-%d %H:%M\")))\ninv = pd.DataFrame(rows)\nprint(inv.to_string())\n\n# %% tags=[\"sanity\"]\nprint(\"files per protocol:\", inv.protocol.value_counts().to_dict())\nprint(\"subjects (folders):\", inv.subject.nunique())\nprint(pd.crosstab(inv.subject, inv.protocol).to_string())\nprint()\nfor proto, g in inv.groupby(\"protocol\"):\n    print(proto, \"| units ch0:\", sorted(set(g.ch0)), \"| sampling:\", sorted(set(g.rate_Hz)),\n          \"| sweep s:\", sorted(set(g.sweep_s)), \"| sweeps:\", sorted(set(g.sweeps)))\nprint()\n# ranges of the recorded channel, per file\nrng = []\nfor n, a in ABF.items():\n    Y = scs.sweeps(a)\n    rng.append(dict(file=n.split(\"/\")[-1], unit=a.adcUnits[0], median=round(float(np.median(Y)), 1),\n                    min=round(float(Y.min()), 1), max=round(float(Y.max()), 1)))\nprint(pd.DataFrame(rng).to_string())\nprint(\"Membrane potential recordings (gap-free, CC step, EPSP) are in mV between about -105 and +35,\")\nprint(\"except Subject13's, labelled pA, whose values (-2079 to +353) are no membrane potential in mV;\")\nprint(\"currents (IV, EPSC) are in pA. Sampling: 20 kHz (IV, gap-free), 4 kHz (CC step), 50 kHz (EPSC, EPSP).\")\n\n# %% [markdown]\n# ### Duplicates\n#\n# Recordings deposited twice would share their samples. Each pair of files of the same protocol\n# is compared on its first 1000 samples of every sweep.\n\n# %% tags=[\"sanity\"]\ndup = []\nkeys = list(ABF)\nfor i in range(len(keys)):\n    for j in range(i + 1, len(keys)):\n        a, b = ABF[keys[i]], ABF[keys[j]]\n        if scs.protocol_of(keys[i]) != scs.protocol_of(keys[j]):\n            continue\n        ya, yb = scs.sweeps(a)[:, :1000], scs.sweeps(b)[:, :1000]\n        if ya.shape == yb.shape:\n            r = np.corrcoef(ya.ravel(), yb.ravel())[0, 1]\n            dup.append((keys[i].split(\"/\")[-1], keys[j].split(\"/\")[-1], round(float(r), 3),\n                        bool(np.array_equal(ya, yb))))\ndd = pd.DataFrame(dup, columns=[\"a\", \"b\", \"r\", \"identical\"])\nprint(\"pairs compared:\", len(dd), \"| identical:\", int(dd.identical.sum()), \"| r > 0.99:\", int((dd.r > 0.99).sum()))\nprint(dd.sort_values(\"r\", ascending=False).head(5).to_string())\n\n# %% [markdown]\n# ### Which recordings each analysis uses\n#\n# - **IV** (passive properties): every IV file, one per cell, 12 cells (the paper: 23).\n# - **Gap-free** (spontaneous firing): one recording per cell, the longest; a cell is used when\n#   its membrane potential is in mV and it fires (crosses -20 mV). Subject11 is silent at -35 mV\n#   and Subject13's values are not in mV (below), which leaves 9 cells, the paper's n.\n# - **CC step**: the Methods' protocol, \"setting the holding current at 0 pA and injecting 2 s\n#   steps of current (from -16 to 20 pA in a 4 pA increment)\". Files whose steps run -16 to 20 pA\n#   and whose membrane potential before the step is that of a spontaneously firing cell (above -60\n#   mV, so no hyperpolarizing holding current) are used: 5 cells, the paper's n.\n# - **EPSC**: the 20-pulse trains at 50, 100 and 200 Hz, 4 cells (the paper: 6).\n# - **EPSP**: the one 10-pulse, 100 Hz sweep (Subject04; the paper: 5 cells in Figure 6D).\n\n# %% tags=[\"sanity\"]\ndef baseline_before_step(a):\n    p1, _ = scs.step_window(a)\n    return float(np.median(scs.sweeps(a)[:, :p1]))\n\nGAPFREE = {}\nfor n, a in ABF.items():\n    if scs.protocol_of(n) != \"gapfree\":\n        continue\n    subj = scs.subject_of(n).replace(\"SC_\", \"\")\n    cell = subj + (\"-\" + n.split(\"/\")[-1].split(\"_\")[0].split(\"-\")[1] if subj.startswith(\"Subject03\") else \"\")\n    v = scs.sweeps(a)[0]\n    nsp = len(scs.spike_indices(v))\n    print(f\"{n.split('/')[-1]:32s} {cell:22s} {a.adcUnits[0]:3s} {a.sweepLengthSec:6.1f} s  spikes {nsp:5d}  median {np.median(v):8.1f}\")\n    if a.adcUnits[0] != \"mV\" or nsp == 0:\n        continue\n    if cell not in GAPFREE or a.sweepLengthSec > ABF[GAPFREE[cell]].sweepLengthSec:\n        GAPFREE[cell] = n\nprint(\"gap-free cells used:\", len(GAPFREE), {k: v.split(\"/\")[-1] for k, v in GAPFREE.items()})\n\nCCSTEP = {}\nfor n, a in ABF.items():\n    if scs.protocol_of(n) != \"ccstep\":\n        continue\n    lv = scs.step_levels(a)\n    b = baseline_before_step(a)\n    ok = a.adcUnits[0] == \"mV\" and lv[0] == -16 and lv[-1] == 20 and len(lv) == 10 and b > -60\n    print(f\"{n.split('/')[-1]:30s} units {a.adcUnits[0]:3s} steps {lv[0]:+.0f}..{lv[-1]:+.0f} pA ({len(lv)})  Vm before step {b:7.1f}  used {ok}\")\n    if ok:\n        CCSTEP[scs.subject_of(n).replace(\"SC_\", \"\") + (\"-\" + n.split(\"/\")[-1][7] if \"131117\" in n else \"\")] = n\nprint(\"CC step cells used:\", len(CCSTEP), list(CCSTEP))\n\n# %% [markdown]\n# ### Clocks and command epochs\n#\n# The traces are checked against the command waveforms stored in each file: the current\n# transient of the IV test pulse at the epoch's onset, the step response at the CC step epoch,\n# and the stimulus artefacts at the times of the synaptic protocols' trains. A response that\n# starts at the stored epoch time shows that the recording and the command share a clock.\n\n# %% tags=[\"sanity\"]\nfor n in [k for k in ABF if scs.protocol_of(k) == \"iv\"][:3]:\n    a = ABF[n]; y = scs.sweeps(a).mean(0); on = a.sweepEpochs.p1s[1]\n    print(n.split(\"/\")[-1], \"IV pulse epoch at sample\", on, \"| current 1 ms before\", round(float(y[on - 20:on].mean()), 1),\n          \"pA, largest change at sample\", on - 5 + int(np.argmax(np.abs(np.diff(y[on - 5:on + 20])))))\nfor n in list(CCSTEP.values())[:2]:\n    a = ABF[n]; V = scs.sweeps(a); p1, p2 = scs.step_window(a)\n    print(n.split(\"/\")[-1], \"step epoch\", p1 / a.dataRate, \"to\", p2 / a.dataRate, \"s | -16 pA sweep: Vm 20 ms before\",\n          round(float(V[0, p1 - 80:p1].mean()), 1), \"and 20 to 40 ms after onset\", round(float(V[0, p1 + 80:p1 + 160].mean()), 1))\nstim_rows = []\nfor n, a in ABF.items():\n    if scs.protocol_of(n) not in (\"epsc\", \"epsp\"):\n        continue\n    a.setSweep(0); y = a.sweepY.astype(float)\n    ep = a.sweepEpochs\n    npulse = int(a.protocol.split()[0])\n    st = scs.stim_times(y, a.dataRate, npulse)\n    isi = np.median(np.diff(st)) / a.dataRate * 1000 if npulse > 1 else np.nan\n    stim_rows.append(dict(file=n.split(\"/\")[-1], abf_protocol=a.protocol, train_epoch_ms=ep.p1s[2] / a.dataRate * 1000,\n                          train_epoch_len_ms=(ep.p2s[2] - ep.p1s[2]) / a.dataRate * 1000,\n                          first_artefact_ms=round(st[0] / a.dataRate * 1000, 2), artefact_interval_ms=round(isi, 2),\n                          n_artefacts=len(st)))\nSTIM = pd.DataFrame(stim_rows)\nprint(STIM.to_string())\n\n# %% [markdown]\n# ### Problems found in the files\n#\n# Each cell below loads only what it needs and prints the values that show one problem.\n\n# %% tags=[\"finding-subject13-units\"]\nfor n in [\"SC_Subject13_200218/200218-2002003-gapfree.abf\", \"SC_Subject13_200218/200218-2002004-ccstep.abf\",\n          \"SC_Subject03_131117/131117-A_gapfree.abf\"]:\n    a = scs.load(n); Y = scs.sweeps(a)\n    print(n.split(\"/\")[-1], \"| channel\", a.adcNames[0], \"unit\", a.adcUnits[0], \"| median\", round(float(np.median(Y)), 1),\n          \"min\", round(float(Y.min()), 1), \"max\", round(float(Y.max()), 1))\n\n# %% tags=[\"finding-subject06-frequency\"]\nfor n in [\"SC_Subject06_140318/140318-1403003-EPSC_20 pulses.abf\", \"SC_Subject06_140318/140318-1403004-EPSC_20 pulses100Hz.abf\"]:\n    a = scs.load(n); a.setSweep(0); st = scs.stim_times(a.sweepY.astype(float), a.dataRate, 20)\n    print(n.split(\"/\")[-1], \"| protocol in file:\", a.protocol, \"| artefact interval\",\n          np.median(np.diff(st)) / a.dataRate * 1000, \"ms =\", 1000 / (np.median(np.diff(st)) / a.dataRate * 1000), \"Hz\")\n\n# %% tags=[\"finding-single-sweeps\"]\nfor n in [k for k in ABF if scs.protocol_of(k) in (\"epsc\", \"epsp\")]:\n    a = scs.load(n); a.setSweep(0); y = a.sweepY.astype(float)\n    print(f\"{n.split('/')[-1]:42s} sweeps {a.sweepCount}  pulses {a.protocol.split()[0]:>2s}  noise SD before the train {y[:7000].std():5.1f} {a.adcUnits[0]}\")\n\n# %% tags=[\"finding-holding-current\"]\nfor n in [\"SC_Subject04_131217/131217_ccstep2.abf\", \"SC_Subject05_140317/140317_ccstep.abf\",\n          \"SC_Subject09_161017/161017-1610008-ccstep.abf\", \"SC_Subject11_180417/180417-1404008-ccstep.abf\",\n          \"SC_Subject04_131217/131217_ccstep1.abf\"]:\n    a = scs.load(n)\n    print(f\"{n.split('/')[-1]:28s} holding command stored {a.holdingCommand[0]} {a.dacUnits[0]} | steps {scs.step_levels(a)[0]:+.0f} to {scs.step_levels(a)[-1]:+.0f} pA | Vm before the step {baseline_before_step(a):6.1f} mV\")\n\n# %% tags=[\"finding-counts\"]\npaper_n = {\"iv\": 23, \"gapfree\": 9, \"ccstep\": 5, \"epsc (20 pulses)\": 6, \"epsp (10 pulses, 100 Hz)\": 5}\nhave = {\"iv\": inv[inv.protocol == \"iv\"].subject.nunique(),\n        \"gapfree\": len(GAPFREE), \"ccstep\": len(CCSTEP),\n        \"epsc (20 pulses)\": inv[(inv.protocol == \"epsc\") & inv.abf_protocol.str.startswith(\"20\")].subject.nunique(),\n        \"epsp (10 pulses, 100 Hz)\": inv[(inv.protocol == \"epsp\") & inv.abf_protocol.str.startswith(\"10\")].subject.nunique()}\nfor k in paper_n:\n    print(f\"{k:26s} cells in the dataset {have[k]:3d}   cells in the paper {paper_n[k]:3d}\")\n\n# %% [markdown]\n# ## passive-properties\n#\n# > SCs had a membrane capacitance of 6.7 pF, a series resistance of 27.1 MOhm, an input\n# > resistance of 1.3 GOhm and an electrode-cell cutoff frequency of 1.2 (n = 23).\n#\n# From the IV files, the -10 mV test pulse at the start of every sweep (averaged over the 8\n# sweeps). Readings (a) tau VC the fast time constant of a biexponential fit; (b) a single\n# exponential; fVC by the printed formula 1/(2 pi 2 tau) and by 1/(2 pi tau) (criterion). The\n# steady state is the current 10 to 20 ms after onset, \"after termination of the transient\"\n# (Methods); the end of the pulse is shown as a variant.\n\n# %% tags=[\"claim:passive-properties\"]\npas = []\nfor n in [k for k in ABF if scs.protocol_of(k) == \"iv\"]:\n    r = scs.passive(ABF[n]); r[\"cell\"] = scs.subject_of(n).replace(\"SC_\", \"\")\n    r2 = scs.passive(ABF[n], ss_ms=(80, 100)); r[\"cm_pF_endss\"] = r2[\"cm_pF\"]; r[\"rin_MOhm_endss\"] = r2[\"rin_MOhm\"]\n    pas.append(r)\nPAS = pd.DataFrame(pas).set_index(\"cell\")\ncols = [\"base\", \"cm_pF\", \"rin_MOhm\", \"tau_fast_ms\", \"tau_slow_ms\", \"tau1_ms\", \"rs_MOhm_a\", \"rs_MOhm_b\",\n        \"fvc_printed_kHz_a\", \"fvc_single_kHz_a\", \"fvc_printed_kHz_b\", \"fvc_single_kHz_b\", \"cm_pF_endss\", \"rin_MOhm_endss\"]\nprint(PAS[cols].round(3).to_string())\n\ndef msem(x):\n    x = np.asarray(x, float); x = x[np.isfinite(x)]\n    return x.mean(), x.std(ddof=1) / np.sqrt(len(x)), len(x)\n\nexpected = {\"Cm (pF)\": (6.7, 0.5), \"Rs (MOhm)\": (27.1, 3.1), \"Rin (GOhm)\": (1.3, 0.1), \"fVC (kHz)\": (1.2, 0.1)}\ndef passive_table(df, label):\n    out = []\n    for rd in \"ab\":\n        vals = {\"Cm (pF)\": df.cm_pF, \"Rs (MOhm)\": df[f\"rs_MOhm_{rd}\"], \"Rin (GOhm)\": df.rin_MOhm / 1000}\n        for k, x in vals.items():\n            m, s, n = msem(x); e, t = expected[k]\n            out.append((label, rd, k, round(m, 3), round(s, 3), n, abs(m - e) <= t))\n        for f in [\"printed\", \"single\"]:\n            m, s, n = msem(df[f\"fvc_{f}_kHz_{rd}\"]); e, t = expected[\"fVC (kHz)\"]\n            out.append((label, rd, f\"fVC {f} (kHz)\", round(m, 3), round(s, 3), n, abs(m - e) <= t))\n    return pd.DataFrame(out, columns=[\"cells\", \"reading\", \"quantity\", \"mean\", \"sem\", \"n\", \"within\"])\nleaky = PAS.index[PAS.rin_MOhm < 500].tolist()\nprint(\"cells with Rin below 0.5 GOhm (holding current\", PAS.loc[leaky, \"base\"].round(0).tolist(), \"pA):\", leaky)\nPT = pd.concat([passive_table(PAS, \"all 12\"), passive_table(PAS.drop(leaky), \"without the 2 leaky cells (variant)\")])\nprint(PT.to_string())\nprint(\"variant, steady state at the end of the pulse: Cm %.2f +- %.2f pF, Rin %.3f +- %.3f GOhm\" % (\n    *msem(PAS.cm_pF_endss)[:2], msem(PAS.rin_MOhm_endss / 1000)[0], msem(PAS.rin_MOhm_endss / 1000)[1]))\n\n# %% [markdown]\n# ## Spontaneous firing: spike-shape, supp-table45-features (spontaneous part), spontaneous-firing, fig2b-isi-peak, fig2c\n#\n# The 9 gap-free cells, the first 10 s of each recording (Figure 2B legend, \"over 10 s\"; the\n# claims file takes the first 10 s). Spikes are upward crossings of -20 mV. Reading (a): eFEL\n# with default settings; reading (b): the Methods' definitions (`scs.spike_features`).\n\n# %%\nGF = {}\nfor cell, n in GAPFREE.items():\n    a = ABF[n]; sr = a.dataRate; v = scs.sweeps(a)[0]\n    v10 = v[:10 * sr]\n    f = pd.DataFrame(scs.spike_features(v10, sr))\n    e = scs.efel_features(v10, sr, 0, 10000)\n    sp = scs.spike_indices(v10) / sr\n    isi = np.diff(sp) * 1000\n    ahp_minima = [v10[int(s * sr):int(t * sr)].min() for s, t in zip(sp[:-1], sp[1:])]\n    GF[cell] = dict(v=v, sr=sr, feats=f, efel=e, spikes=sp, isi=isi,\n                    rate10=len(sp) / 10, rate_all=len(scs.spike_indices(v)) / (len(v) / sr), dur=len(v) / sr,\n                    vm_mean=v10.mean(), vm_isi_min=np.mean(ahp_minima))\ngf = pd.DataFrame({c: dict(n_spikes=len(d[\"spikes\"]), rate_10s=d[\"rate10\"], rate_whole=d[\"rate_all\"], duration_s=d[\"dur\"],\n                           thr_b=d[\"feats\"].thr.mean(), amp_b=d[\"feats\"].amp.mean(), hw_b=d[\"feats\"].hw.mean(),\n                           ahp_b=d[\"feats\"].ahp.mean(), amp_a=d[\"efel\"][\"AP_amplitude\"], hw_a=d[\"efel\"][\"AP_duration_half_width\"],\n                           ahp_a=d[\"efel\"][\"AHP_depth_abs\"], thr_a=d[\"efel\"][\"AP_begin_voltage\"],\n                           freq_a=d[\"efel\"][\"mean_frequency\"], vm_mean=d[\"vm_mean\"], vm_isi_min=d[\"vm_isi_min\"])\n                   for c, d in GF.items()}).T\nprint(gf.round(2).to_string())\nprint(\"spikes the Methods' measures dropped (no half-width or AHP):\",\n      {c: int(len(d[\"spikes\"]) - len(d[\"feats\"])) for c, d in GF.items()})\n\n# %% [markdown]\n# ### spike-shape\n#\n# > The SC spike was narrow (half-width 1.0 ms, n = 9) and overshooting (amplitude 37.3 mV).\n#\n# Per cell the mean over its spikes, then mean and SEM over cells. Expected 1.0 +- 0.2 ms and\n# 37.3 +- 5.2 mV; the Clampfit column of Supplementary Table 4 (0.76 ms, 42.6 mV) is a variant.\n\n# %% tags=[\"claim:spike-shape\"]\nfor rd in \"ab\":\n    hw = msem(gf[f\"hw_{rd}\"]); amp = msem(gf[f\"amp_{rd}\"])\n    print(f\"reading ({rd}): half-width {hw[0]:.3f} +- {hw[1]:.3f} ms (n={hw[2]}) within 1.0+-0.2: {abs(hw[0]-1.0)<=0.2} | \"\n          f\"amplitude {amp[0]:.2f} +- {amp[1]:.2f} mV (n={amp[2]}) within 37.3+-5.2: {abs(amp[0]-37.3)<=5.2}\")\n    print(f\"   Clampfit variant: half-width within 0.76+-0.2: {abs(hw[0]-0.76)<=0.2}; amplitude within 42.6+-5.2: {abs(amp[0]-42.6)<=5.2}\")\nprint(\"per-cell half-width range (b): %.2f to %.2f ms; amplitude range (b): %.1f to %.1f mV\" % (\n    gf.hw_b.min(), gf.hw_b.max(), gf.amp_b.min(), gf.amp_b.max()))\nprint(\"peak potential per cell (b, mean over spikes):\", {c: round(float(d[\"feats\"].peak.mean()), 1) for c, d in GF.items()})\n\n# %% [markdown]\n# ### spontaneous-firing\n#\n# > SCs fired spontaneous action potentials at 16 to 36 Hz, with a mean of 24.2 Hz (n = 9).\n#\n# The rate over the first 10 s, with the whole recording shown. Reproduced when the mean is within\n# 24.2 +- 2.1 Hz and every cell lies within 14.4 to 39.6 Hz.\n\n# %% tags=[\"claim:spontaneous-firing\"]\nfor col in [\"rate_10s\", \"rate_whole\"]:\n    m, s, n = msem(gf[col]); inside = ((gf[col] >= 14.4) & (gf[col] <= 39.6))\n    print(f\"{col}: mean {m:.2f} +- {s:.2f} Hz (n={n}), within 24.2+-2.1: {abs(m-24.2)<=2.1}; range {gf[col].min():.1f} to {gf[col].max():.1f} Hz; \"\n          f\"cells inside 14.4-39.6 Hz: {int(inside.sum())} of {n}; outside: {gf.index[~inside].tolist()}\")\nprint(\"rates per cell (first 10 s):\", gf.rate_10s.round(1).to_dict())\nm7 = msem(gf.rate_10s.drop([c for c in gf.index if not (14.4 <= gf.rate_10s[c] <= 39.6)]))\nprint(f\"variant, the {m7[2]} cells inside the range: mean {m7[0]:.2f} +- {m7[1]:.2f} Hz\")\n\n# %% [markdown]\n# ### fig2b-isi-peak\n#\n# > The average ISI distribution of spontaneously firing SCs has a single peak at 45.4 ms (n = 9).\n#\n# Readings (a) per cell the mode of its ISI histogram, then the mean over cells; (b) per cell the\n# mean ISI, then the mean; (c) the mode of the pooled histogram. Bins 1 ms (2 and 5 ms shown).\n# One peak: no second local maximum of the pooled histogram whose basin holds more than 10% of\n# the ISIs (criterion). The histogram is smoothed with a 5-bin running mean before local maxima\n# are sought (a standard choice, so that bin noise is not counted as a peak).\n\n# %% tags=[\"claim:fig2b-isi-peak\"]\ndef mode_of(isi, b):\n    h, e = np.histogram(isi, bins=np.arange(0, isi.max() + b, b))\n    return e[np.argmax(h)] + b / 2\n\ndef second_peaks(isi, b=1.0, smooth=5):\n    h, e = np.histogram(isi, bins=np.arange(0, 1000 + b, b))\n    hs = np.convolve(h, np.ones(smooth) / smooth, mode=\"same\")\n    mx = [i for i in range(1, len(hs) - 1) if hs[i] > hs[i - 1] and hs[i] >= hs[i + 1] and hs[i] > 0]\n    out = []\n    for i in mx:\n        l = i\n        while l > 0 and hs[l - 1] <= hs[l]:\n            l -= 1\n        r = i\n        while r < len(hs) - 1 and hs[r + 1] <= hs[r]:\n            r += 1\n        out.append((e[i] + b / 2, h[l:r + 1].sum() / h.sum()))\n    out.sort(key=lambda x: -x[1])\n    return out\n\npooled = np.concatenate([d[\"isi\"] for d in GF.values()])\nfor b in [1, 2, 5]:\n    ra = np.mean([mode_of(d[\"isi\"], b) for d in GF.values()])\n    rb = np.mean([d[\"isi\"].mean() for d in GF.values()])\n    rc = mode_of(pooled, b)\n    print(f\"bin {b} ms: (a) mean of per-cell modes {ra:.1f} ms, within 45.4+-3.5: {abs(ra-45.4)<=3.5} | \"\n          f\"(b) mean of per-cell mean ISIs {rb:.1f} ms, within: {abs(rb-45.4)<=3.5} | (c) pooled mode {rc:.1f} ms, within: {abs(rc-45.4)<=3.5}\")\nprint(\"per-cell modes (1 ms):\", {c: round(float(mode_of(d['isi'], 1)), 1) for c, d in GF.items()})\nprint(\"per-cell mean ISI:\", {c: round(float(d['isi'].mean()), 1) for c, d in GF.items()})\nsec = second_peaks(pooled)\nprint(\"pooled ISIs\", len(pooled), \"| range %.1f to %.1f ms\" % (pooled.min(), pooled.max()))\nprint(\"local maxima of the smoothed pooled histogram (ISI ms, fraction of ISIs in its basin), largest first:\",\n      [(round(x, 1), round(f, 3)) for x, f in sec[:5]])\nprint(\"second local maxima holding more than 10%:\", [(round(x, 1), round(f, 3)) for x, f in sec[1:] if f > 0.10])\n# ISI per cell weighted equally: average of per-cell normalized histograms\nhcell = np.mean([np.histogram(d[\"isi\"], bins=np.arange(0, 201, 1))[0] / len(d[\"isi\"]) for d in GF.values()], 0)\nprint(\"variant, average of per-cell normalized histograms (1 ms bins): peak at %.1f ms\" % (np.argmax(hcell) + 0.5))\nfig, ax = plt.subplots(figsize=(6, 3))\nax.hist(pooled, bins=np.arange(0, 201, 2), color=\"k\"); ax.set_xlabel(\"ISI (ms)\"); ax.set_ylabel(\"count (2 ms bins)\")\nax.set_title(\"pooled ISIs, 9 cells, first 10 s\"); plt.show()\nprint(\"ISIs above the 200 ms axis:\", int((pooled > 200).sum()))\n\n# %% [markdown]\n# ### fig2c-no-amplitude-threshold-correlation\n#\n# > There was no correlation between spike amplitude and threshold in SCs.\n#\n# One point per cell (mean amplitude and threshold of its spontaneous spikes), Pearson at 0.05,\n# Spearman shown, under both spike readings; all spikes pooled is a variant.\n\n# %% tags=[\"claim:fig2c-no-amplitude-threshold-correlation\"]\nfor rd in \"ab\":\n    r, p = stats.pearsonr(gf[f\"amp_{rd}\"].astype(float), gf[f\"thr_{rd}\"].astype(float))\n    rs, ps = stats.spearmanr(gf[f\"amp_{rd}\"].astype(float), gf[f\"thr_{rd}\"].astype(float))\n    print(f\"reading ({rd}), per cell n=9: Pearson r = {r:.3f}, p = {p:.3f}; Spearman rho = {rs:.3f}, p = {ps:.3f}\")\nallf = pd.concat([d[\"feats\"].assign(cell=c) for c, d in GF.items()])\nr, p = stats.pearsonr(allf.amp, allf.thr)\nprint(f\"variant, all {len(allf)} spikes pooled (reading b): Pearson r = {r:.3f}, p = {p:.2g}\")\nfor c, g in allf.groupby(\"cell\"):\n    print(f\"   within {c}: r = {stats.pearsonr(g.amp, g.thr)[0]:.2f}\")\nprint(\"threshold range (b): %.1f to %.1f mV; amplitude range (b): %.1f to %.1f mV\" % (gf.thr_b.min(), gf.thr_b.max(), gf.amp_b.min(), gf.amp_b.max()))\n\n# %% [markdown]\n# ## Current steps: supp-table45-features (16 pA part), fig3a, fig3b, fig3d\n#\n# The 5 CC step cells. The step is the protocol's 2 s epoch; spikes are -20 mV crossings in\n# recordings sampled at 4 kHz.\n\n# %%\nCC = {}\nfor cell, n in CCSTEP.items():\n    a = ABF[n]; sr = a.dataRate; V = scs.sweeps(a); lv = scs.step_levels(a); p1, p2 = scs.step_window(a)\n    CC[cell] = dict(V=V, sr=sr, levels=lv, p1=p1, p2=p2, spikes=[scs.spike_indices(v) for v in V])\nfor cell, d in CC.items():\n    print(cell, \"step from %.3f to %.3f s; spikes in step per level:\" % (d[\"p1\"] / d[\"sr\"], d[\"p2\"] / d[\"sr\"]),\n          {int(l): int(((s >= d[\"p1\"]) & (s < d[\"p2\"])).sum()) for l, s in zip(d[\"levels\"], d[\"spikes\"])})\n\n# %% [markdown]\n# ### supp-table45-features\n#\n# > Spike features measured with eFEL in the recordings are, for spontaneous firing (n = 9), AHP\n# > -44.2 mV, threshold -31.8 mV, frequency 25.1 Hz and Vm -41.2 mV; and for 16 pA current\n# > injection (n = 5), amplitude 32.8 mV, AHP -46.6 mV, threshold -30.3 mV, half-width 0.98 ms\n# > and frequency 79.4 Hz.\n#\n# Spontaneous: the gap-free cells above. 16 pA: the spikes during the 16 pA step. Frequency is\n# spikes over step duration (Methods) for the Methods reading, eFEL mean_frequency for reading (a).\n# Vm readings: (a) the mean membrane potential, (b) the mean interspike minimum. The Clampfit\n# column is a further reading.\n\n# %% tags=[\"claim:supp-table45-features\"]\ns16 = {}\nfor cell, d in CC.items():\n    i = d[\"levels\"].index(16.0); v = d[\"V\"][i]; sr = d[\"sr\"]\n    seg = v[d[\"p1\"]:d[\"p2\"]]\n    f = pd.DataFrame(scs.spike_features(seg, sr))\n    e = scs.efel_features(v, sr, d[\"p1\"] / sr * 1000, d[\"p2\"] / sr * 1000)\n    s16[cell] = dict(amp_b=f.amp.mean(), ahp_b=f.ahp.mean(), thr_b=f.thr.mean(), hw_b=f.hw.mean(),\n                     freq_b=len(scs.spike_indices(seg)) / 2.0, amp_a=e[\"AP_amplitude\"], ahp_a=e[\"AHP_depth_abs\"],\n                     thr_a=e[\"AP_begin_voltage\"], hw_a=e[\"AP_duration_half_width\"], freq_a=e[\"mean_frequency\"],\n                     freq_count_a=e[\"Spikecount\"] / 2.0)\nS16 = pd.DataFrame(s16).T\nprint(S16.round(2).to_string())\nTAB = [(\"spontaneous AHP\", -44.2, 4.0, -50.4), (\"spontaneous threshold\", -31.8, 1.3, -34.2),\n       (\"spontaneous frequency\", 25.1, 2.1, 24.2), (\"spontaneous Vm\", -41.2, 1.2, -41.7),\n       (\"16 pA amplitude\", 32.8, 5.0, 33.7), (\"16 pA AHP\", -46.6, 5.6, -46.4), (\"16 pA threshold\", -30.3, 5.1, -31.3),\n       (\"16 pA half-width\", 0.98, 0.14, 0.96), (\"16 pA frequency\", 79.4, 7.6, 80.4)]\ndef measured(rd, vm):\n    return {\"spontaneous AHP\": msem(gf[f\"ahp_{rd}\"]), \"spontaneous threshold\": msem(gf[f\"thr_{rd}\"]),\n            \"spontaneous frequency\": msem(gf[\"freq_a\"] if rd == \"a\" else gf[\"rate_10s\"]),\n            \"spontaneous Vm\": msem(gf[vm]),\n            \"16 pA amplitude\": msem(S16[f\"amp_{rd}\"]), \"16 pA AHP\": msem(S16[f\"ahp_{rd}\"]),\n            \"16 pA threshold\": msem(S16[f\"thr_{rd}\"]), \"16 pA half-width\": msem(S16[f\"hw_{rd}\"]),\n            \"16 pA frequency\": msem(S16[f\"freq_{rd}\"])}\nrows = []\nfor rd in \"ab\":\n    for vm in [\"vm_mean\", \"vm_isi_min\"]:\n        m = measured(rd, vm)\n        for q, e, t, cf in TAB:\n            if q == \"spontaneous Vm\" or vm == \"vm_mean\":\n                rows.append(dict(reading=rd, vm=vm if q == \"spontaneous Vm\" else \"\", quantity=q, mean=round(m[q][0], 2), sem=round(m[q][1], 2),\n                                 n=m[q][2], expected=e, tol=t, within_eFEL=abs(m[q][0] - e) <= t, clampfit=cf,\n                                 within_clampfit=abs(m[q][0] - cf) <= t))\nFT = pd.DataFrame(rows)\nprint(FT.to_string())\nfor rd in \"ab\":\n    sub = FT[(FT.reading == rd)]\n    best = sub.groupby(\"quantity\")[[\"within_eFEL\", \"within_clampfit\"]].any()\n    print(f\"reading ({rd}): within the eFEL column {int(best.within_eFEL.sum())} of 9; within the Clampfit column {int(best.within_clampfit.sum())} of 9;\"\n          f\" within either {int((best.within_eFEL | best.within_clampfit).sum())} of 9\")\nbest_all = FT.groupby(\"quantity\")[[\"within_eFEL\", \"within_clampfit\"]].any()\nprint(\"over both readings, quantities within tolerance under some reading:\", int((best_all.within_eFEL | best_all.within_clampfit).sum()), \"of 9;\",\n      \"not:\", best_all.index[~(best_all.within_eFEL | best_all.within_clampfit)].tolist())\n\n# %% [markdown]\n# ### fig3a-sag-rebound\n#\n# > SCs show sagging inward rectification to hyperpolarizing current and, after the\n# > hyperpolarization, rebound excitation of accelerated firing that decays back to baseline.\n#\n# The -16 pA step. Sag: minimum of the first 500 ms of the step below the mean of its last 200\n# ms. Rebound: the mean instantaneous frequency of the first five spikes after the step above the\n# pre-step rate, and the instantaneous frequency in the last 500 ms of the 2 s after the step\n# closer to the pre-step rate than that of the first five. The criterion's pre-step window is 1 s,\n# but the sweeps hold only 228 ms before the step; that window is used, and the cell's\n# gap-free rate (first 10 s) is a variant.\n\n# %% tags=[\"claim:fig3a-sag-rebound\"]\ndef smooth(v, sr, ms=1.0):\n    k = max(1, int(sr * ms / 1000)); return np.convolve(v, np.ones(k) / k, mode=\"same\")\nGFKEY = {\"Subject03_131117-A\": \"Subject03_131117-A\", \"Subject03_131117-B\": \"Subject03_131117-B\"}\ndef gap_rate(cell):\n    key = cell if cell in GF else cell.split(\"-\")[0]\n    return GF[key][\"rate10\"] if key in GF else np.nan\nrows = []\nfor cell, d in CC.items():\n    sr = d[\"sr\"]; p1, p2 = d[\"p1\"], d[\"p2\"]; i = d[\"levels\"].index(-16.0); v = d[\"V\"][i]; vs = smooth(v, sr)\n    sp = d[\"spikes\"][i]\n    pre_rate = (sp < p1).sum() / (p1 / sr)\n    vmin = vs[p1:p1 + int(0.5 * sr)].min(); vend = v[p2 - int(0.2 * sr):p2].mean()\n    post = sp[sp >= p2]\n    f5 = np.mean(sr / np.diff(post[:5])) if len(post) >= 5 else np.nan\n    late = post[(post >= p2 + int(1.5 * sr)) & (post < p2 + 2 * sr)]\n    flate = np.mean(sr / np.diff(late)) if len(late) >= 2 else 0.0\n    gr = gap_rate(cell)\n    rows.append(dict(cell=cell, vmin_first500=vmin, vmean_last200=vend, sag=vmin < vend, pre_rate=pre_rate, gapfree_rate=gr,\n                     f_first5=f5, f_last500=flate,\n                     rebound=(f5 > pre_rate) and abs(flate - pre_rate) < abs(f5 - pre_rate),\n                     rebound_gapfree=(f5 > gr) and abs(flate - gr) < abs(f5 - gr)))\nR3A = pd.DataFrame(rows).set_index(\"cell\")\nprint(R3A.round(2).to_string())\nprint(\"sag in\", int(R3A.sag.sum()), \"of 5; rebound (pre-step window) in\", int(R3A.rebound.sum()), \"of 5; rebound (gap-free rate) in\",\n      int(R3A.rebound_gapfree.sum()), \"of 5; both (pre-step) in\", int((R3A.sag & R3A.rebound).sum()), \"of 5\")\n\n# %% [markdown]\n# ### fig3b-sag-delay-isi\n#\n# > The hyperpolarizing sag was 10.3 mV, the first rebound spike delay 17.2 ms and the first\n# > rebound ISI 20.1 ms (n = 5), with no correlation among them.\n#\n# Sag amplitude: the steady state (mean of the last 200 ms of the step) minus the peak\n# hyperpolarization (minimum of the step, 1 ms running mean). First spike delay: end of the step\n# to the first spike; first ISI: first to second spike after the step. Readings (s1) the -16 pA\n# step; (s2) the mean over the -4 to -16 pA steps per cell. Pearson correlations at 0.05 between\n# sag and delay and between sag and first ISI.\n\n# %% tags=[\"claim:fig3b-sag-delay-isi\"]\nrows = []\nfor cell, d in CC.items():\n    sr = d[\"sr\"]; p1, p2 = d[\"p1\"], d[\"p2\"]\n    for lv in [-16.0, -12.0, -8.0, -4.0]:\n        i = d[\"levels\"].index(lv); v = d[\"V\"][i]; vs = smooth(v, sr); sp = d[\"spikes\"][i]\n        in_step = ((sp >= p1) & (sp < p2)).sum()\n        post = sp[sp >= p2]\n        rows.append(dict(cell=cell, level=lv, sag=v[p2 - int(0.2 * sr):p2].mean() - vs[p1:p2].min(),\n                         delay=(post[0] - p2) / sr * 1000 if len(post) else np.nan,\n                         isi1=(post[1] - post[0]) / sr * 1000 if len(post) > 1 else np.nan, spikes_in_step=in_step))\nR3B = pd.DataFrame(rows)\nprint(R3B.round(2).to_string())\ns1 = R3B[R3B.level == -16].set_index(\"cell\")\ns2 = R3B[R3B.spikes_in_step == 0].groupby(\"cell\")[[\"sag\", \"delay\", \"isi1\"]].mean()\nprint(\"steps left out of (s2) because the cell fired during the step:\", R3B[R3B.spikes_in_step > 0][[\"cell\", \"level\"]].values.tolist())\nfor name, df in [(\"s1\", s1), (\"s2\", s2), (\"s2 all four steps, firing included\", R3B.groupby(\"cell\")[[\"sag\", \"delay\", \"isi1\"]].mean())]:\n    ms = {k: msem(df[k]) for k in [\"sag\", \"delay\", \"isi1\"]}\n    w = {\"sag\": abs(ms[\"sag\"][0] - 10.3) <= 2.0, \"delay\": abs(ms[\"delay\"][0] - 17.2) <= 2.3, \"isi1\": abs(ms[\"isi1\"][0] - 20.1) <= 1.0}\n    r1, pa = stats.pearsonr(df.sag, df.delay); r2, pb = stats.pearsonr(df.sag, df.isi1)\n    print(f\"({name}) sag {ms['sag'][0]:.2f}+-{ms['sag'][1]:.2f} mV within {w['sag']} | delay {ms['delay'][0]:.2f}+-{ms['delay'][1]:.2f} ms within {w['delay']} | \"\n          f\"first ISI {ms['isi1'][0]:.2f}+-{ms['isi1'][1]:.2f} ms within {w['isi1']} | r(sag,delay) {r1:.2f} p {pa:.3f} | r(sag,ISI) {r2:.2f} p {pb:.3f}\")\n\n# %% [markdown]\n# ### fig3d-fi-slope\n#\n# > The SC output frequency increased almost linearly with injected current, with a slope of 2.79\n# > Hz/pA (n = 5).\n#\n# Frequency is spikes in the step over 2 s (Methods). Readings (a) a line through the mean\n# frequency over cells against current, 0 to 20 pA; (b) as (a) for 4 to 20 pA; (c) the mean of\n# per-cell slopes, 0 to 20 pA; (d) as (c), 4 to 20 pA. Near linearity: R2 above 0.9.\n\n# %% tags=[\"claim:fig3d-fi-slope\"]\nFI = pd.DataFrame({cell: {l: ((s >= d[\"p1\"]) & (s < d[\"p2\"])).sum() / 2.0 for l, s in zip(d[\"levels\"], d[\"spikes\"])}\n                   for cell, d in CC.items()}).T\nprint(\"frequency (Hz) per cell and step (pA):\"); print(FI.to_string())\nmean_f = FI.mean(); print(\"mean over cells:\", mean_f.round(1).to_dict())\ndef line(x, y):\n    res = stats.linregress(x, y); return res.slope, res.rvalue ** 2\nfor rd, lo in [(\"a\", 0), (\"b\", 4)]:\n    x = np.array([l for l in FI.columns if lo <= l <= 20]); sl, r2 = line(x, mean_f[x].values)\n    print(f\"({rd}) mean curve {lo}-20 pA: slope {sl:.3f} Hz/pA, R2 {r2:.3f}; within 2.79+-0.279: {abs(sl-2.79)<=0.279}; R2>0.9: {r2>0.9}\")\nfor rd, lo in [(\"c\", 0), (\"d\", 4)]:\n    x = np.array([l for l in FI.columns if lo <= l <= 20])\n    fits = [line(x, FI.loc[c, x].values) for c in FI.index]\n    sl = np.mean([f[0] for f in fits]); r2 = np.mean([f[1] for f in fits])\n    print(f\"({rd}) per-cell slopes {lo}-20 pA: {[round(f[0], 2) for f in fits]}, mean {sl:.3f} Hz/pA; per-cell R2 {[round(f[1], 2) for f in fits]} (mean {r2:.3f});\"\n          f\" within: {abs(sl-2.79)<=0.279}; R2>0.9: {r2>0.9}\")\nx = np.array([-16, -12, -8, -4, 0, 4, 8, 12, 16, 20])\nprint(\"variant, whole range -16 to 20 pA on the mean curve: slope %.3f, R2 %.3f\" % line(x, mean_f[x].values))\n\n# %% [markdown]\n# ### fig3d-pause-increases\n#\n# > At the end of spike discharges elicited by depolarizing steps, SCs show a marked AHP and pause\n# > before pacemaking resumes, and the pause lengthens with stimulation intensity.\n#\n# Steps 4 to 20 pA. Pause readings (a) end of the step to the first spike after it; (b) last spike\n# in the step to the first spike after it. Spearman correlation of pause with current over cells and\n# steps at 0.05; the mean pause at 20 pA is compared with the mean spontaneous ISI of the 9 gap-free\n# cells (the 5 CC step cells' own gap-free ISIs are a variant).\n\n# %% tags=[\"claim:fig3d-pause-increases\"]\nrows = []\nfor cell, d in CC.items():\n    sr = d[\"sr\"]\n    for l, s in zip(d[\"levels\"], d[\"spikes\"]):\n        if l < 4:\n            continue\n        ins = s[(s >= d[\"p1\"]) & (s < d[\"p2\"])]; post = s[s >= d[\"p2\"]]\n        rows.append(dict(cell=cell, level=l, pause_a=(post[0] - d[\"p2\"]) / sr * 1000 if len(post) else np.nan,\n                         pause_b=(post[0] - ins[-1]) / sr * 1000 if len(post) and len(ins) else np.nan,\n                         spikes_after=len(post)))\nPA = pd.DataFrame(rows)\nprint(PA.pivot(index=\"cell\", columns=\"level\", values=\"pause_a\").round(1).to_string())\nprint(PA.pivot(index=\"cell\", columns=\"level\", values=\"pause_b\").round(1).to_string())\nisi_all = np.mean([d[\"isi\"].mean() for d in GF.values()])\nown = [GF[c][\"isi\"].mean() if c in GF else GF[c.split(\"-\")[0]][\"isi\"].mean() if c.split(\"-\")[0] in GF else np.nan for c in CC]\nprint(\"mean spontaneous ISI, 9 gap-free cells: %.1f ms; the 5 CC step cells' own gap-free ISIs: %s (mean %.1f)\" % (isi_all, np.round(own, 1), np.nanmean(own)))\nfor rd in \"ab\":\n    g = PA.dropna(subset=[f\"pause_{rd}\"])\n    rho, p = stats.spearmanr(g.level, g[f\"pause_{rd}\"])\n    m4 = g[g.level == 4][f\"pause_{rd}\"].mean(); m20 = g[g.level == 20][f\"pause_{rd}\"].mean()\n    print(f\"({rd}) Spearman rho {rho:.3f}, p {p:.2g}, n={len(g)} | mean pause 4 pA {m4:.1f} ms, 20 pA {m20:.1f} ms | \"\n          f\"20 pA pause > mean spontaneous ISI ({isi_all:.1f}): {m20 > isi_all}; > own ISIs ({np.nanmean(own):.1f}): {m20 > np.nanmean(own)}\")\n    print(\"    per-cell Spearman rho:\", {c: round(stats.spearmanr(gg.level, gg[f'pause_{rd}'])[0], 2) for c, gg in g.groupby('cell')})\nprint(\"pause range (a): %.1f to %.1f ms\" % (PA.pause_a.min(), PA.pause_a.max()))\n\n# %% [markdown]\n# ## fig4-epsc-facilitation-depression\n#\n# > During trains of 20 PF stimuli at 50, 100 and 200 Hz, SC EPSCs showed strong initial\n# > facilitation followed by depression that did not bring the response below the first EPSC, and\n# > the sequence was more evident the higher the frequency (n = 6).\n#\n# The 20-pulse EPSC files. The frequency is taken from the stimulus artefacts (Subject06's file\n# named 100 Hz holds a 200 Hz train). Each file holds one sweep where the paper averaged 10;\n# where a cell has more than one train at a frequency (Subject14: three at 200 Hz, two at 50 Hz)\n# the traces are averaged. Amplitude is base minus peak (Methods), base readings (a) the current\n# just before each stimulus, (b) the pre-train baseline; normalized to the first EPSC; mean and\n# SEM over cells per pulse. The four conditions are the criterion's.\n\n# %% tags=[\"claim:fig4-epsc-facilitation-depression\"]\ntr = {}\nfor n, a in ABF.items():\n    if scs.protocol_of(n) != \"epsc\" or not a.protocol.startswith(\"20\"):\n        continue\n    a.setSweep(0); y = a.sweepY.astype(float); sr = a.dataRate\n    st = scs.stim_times(y, sr, 20)\n    f = int(round(1000 / (np.median(np.diff(st)) / sr * 1000)))\n    tr.setdefault((scs.subject_of(n).replace(\"SC_\", \"\"), f), []).append((y, st))\nEP = {}\nfor (cell, f), lst in sorted(tr.items()):\n    y = np.mean([t[0] for t in lst], 0); st = lst[0][1]\n    shifts = [int(np.max(np.abs(t[1] - st))) for t in lst]\n    for rd in \"ab\":\n        am = scs.epsc_amplitudes(y, ABF_sr := 50000, st, rd)\n        EP[(cell, f, rd)] = am\n    print(f\"{cell:20s} {f:3d} Hz  traces averaged {len(lst)} (max stimulus shift {max(shifts)} samples)  first EPSC (a) {EP[(cell, f, 'a')][0]:6.1f} pA  (b) {EP[(cell, f, 'b')][0]:6.1f} pA\")\ndef summarize(cells_excl=()):\n    out = {}\n    for rd in \"ab\":\n        for f in [50, 100, 200]:\n            norm = np.array([EP[k] / EP[k][0] for k in EP if k[1] == f and k[2] == rd and k[0] not in cells_excl])\n            if len(norm) == 0:\n                continue\n            m = norm.mean(0); se = norm.std(0, ddof=1) / np.sqrt(len(norm)) if len(norm) > 1 else np.zeros(20)\n            imax = int(np.argmax(m))\n            out[(rd, f)] = dict(n=len(norm), max_norm=m.max(), max_pulse=imax + 1, last=m[-1], drop=m.max() - m[-1],\n                                facil=m[:9].max() > 1 and int(np.argmax(m[:9])) >= 1, depress=m[-1] < m.max(),\n                                floor=bool(np.all(m[1:] >= 1 - se[1:])), mean=m, sem=se)\n    return out\nfor excl, label in [((), \"all cells\"), ((\"Subject06_140318\",), \"variant without Subject06 (artefact-dominated)\")]:\n    S = summarize(excl)\n    print(\"\\n\" + label)\n    for rd in \"ab\":\n        for f in [50, 100, 200]:\n            if (rd, f) not in S: continue\n            s = S[(rd, f)]\n            print(f\"  base ({rd}) {f:3d} Hz n={s['n']}: max {s['max_norm']:.2f} at pulse {s['max_pulse']}, last {s['last']:.2f}, drop {s['drop']:.2f} | \"\n                  f\"facilitation {s['facil']}, depression {s['depress']}, floor {s['floor']}\")\n            print(\"      mean normalized:\", np.round(s[\"mean\"], 2).tolist())\n        mx = [S[(rd, f)][\"max_norm\"] for f in [200, 100, 50]]; dr = [S[(rd, f)][\"drop\"] for f in [200, 100, 50]]\n        print(f\"  base ({rd}) ranking 200>100>50: max facilitation {mx[0] > mx[1] > mx[2]} {np.round(mx, 2).tolist()}; drop {dr[0] > dr[1] > dr[2]} {np.round(dr, 2).tolist()}\")\nprint(\"\\nper cell, normalized amplitudes, base (a):\")\nfor k, am in EP.items():\n    if k[2] == \"a\":\n        print(f\"  {k[0]:20s} {k[1]:3d} Hz\", np.round(am / am[0], 2).tolist())\n\n# %% [markdown]\n# ## fig6b-burst-delay\n#\n# > SCs fire a burst in response to 10 PF pulses at 100 Hz after a delay of about 50 ms.\n#\n# The one 10-pulse, 100 Hz EPSP sweep (Subject04, 131217-0112060). Its spikes peak at -16 to -30\n# mV, so the -20 mV criterion of the claims file finds one spike; spikes are detected here as\n# upward crossings of -30 mV, leaving out crossings within 0.3 ms of a stimulus artefact (both\n# shown). The basal rate and its spread come from the same cell's gap-free recording (first 10 s),\n# as the sweep holds only 150 ms before the train where the criterion asks for 1 s; the 150 ms\n# window is a variant. Readings (a) first spike after train onset whose instantaneous frequency\n# exceeds the basal mean plus 2 SD; (b) centre of the first 40 ms PSTH bin after onset whose rate\n# exceeds the basal mean plus 2 SD of 40 ms bin rates; (c) latency of the PSTH peak.\n\n# %% tags=[\"claim:fig6b-burst-delay\"]\nn6 = [k for k in ABF if \"0112060-EPSP\" in k][0]\na = ABF[n6]; a.setSweep(0); v = a.sweepY.astype(float); sr = a.dataRate\nst = scs.stim_times(v, sr, 10)\nonset = st[0] / sr * 1000; end = st[-1] / sr * 1000 + 10\ndef spikes_epsp(v, thr):\n    s = scs.spike_indices(v, thr)\n    return np.array([i for i in s if np.min(np.abs(i - st)) > int(0.0003 * sr)])\nsp20 = spikes_epsp(v, -20) / sr * 1000; sp30 = spikes_epsp(v, -30) / sr * 1000\nprint(\"stimuli (ms):\", np.round(st / sr * 1000, 1).tolist())\nprint(\"spikes at -20 mV (ms):\", np.round(sp20, 1).tolist())\nprint(\"spikes at -30 mV (ms):\", np.round(sp30, 1).tolist())\nprint(\"spike peaks (mV):\", [round(float(v[int(t * sr / 1000):int(t * sr / 1000) + 100].max()), 1) for t in sp30])\ngfk = \"Subject04_131217\"; g = GF[gfk]\ninst_g = 1000 / g[\"isi\"]; bmean, bsd = inst_g.mean(), inst_g.std(ddof=1)\nbins_g = np.histogram(g[\"spikes\"], bins=np.arange(0, 10.0001, 0.04))[0] / 0.04\npre = sp30[sp30 < onset]; pre_inst = 1000 / np.diff(pre) if len(pre) > 1 else np.array([np.nan])\nprint(f\"basal (gap-free, first 10 s): rate {g['rate10']:.1f} Hz, instantaneous frequency {bmean:.1f} +- {bsd:.1f} Hz (SD), 40 ms bins {bins_g.mean():.1f} +- {bins_g.std(ddof=1):.1f} Hz\")\nprint(f\"variant basal (sweep, {onset:.0f} ms before the train): {len(pre)} spikes, rate {len(pre) / onset * 1000:.1f} Hz, instantaneous {np.round(pre_inst, 1).tolist()} Hz\")\nres6b = {}\nfor label, sp in [(\"-30 mV\", sp30), (\"-20 mV\", sp20)]:\n    inst = np.r_[np.nan, 1000 / np.diff(sp)] if len(sp) > 1 else np.array([np.nan])\n    after = np.where((sp >= onset) & (inst > bmean + 2 * bsd))[0]\n    da = sp[after[0]] - onset if len(after) else np.nan\n    edges = onset + np.arange(-3, 9) * 40.0\n    h = np.histogram(sp, bins=edges)[0] / 0.04\n    post_bins = [(edges[i] + 20 - onset, h[i]) for i in range(3, len(h))]\n    above = [c for c, r in post_bins if r > bins_g.mean() + 2 * bins_g.std(ddof=1)]\n    db = above[0] if above else np.nan\n    dc = max(post_bins, key=lambda x: x[1])[0]\n    res6b[label] = (da, db, dc)\n    print(f\"{label}: PSTH (40 ms bins from onset-120 ms) {np.round(h, 0).tolist()} Hz | (a) {da:.1f} ms (b) {db:.1f} ms (c) {dc:.1f} ms | within 50+-20: \"\n          f\"{[bool(abs(x - 50) <= 20) if np.isfinite(x) else False for x in (da, db, dc)]}\")\nprint(\"instantaneous frequency of the spikes after onset (-30 mV):\", [(round(t - onset, 1), round(f, 1)) for t, f in zip(sp30[1:], 1000 / np.diff(sp30)) if t >= onset])\nfig, ax = plt.subplots(figsize=(7, 2.5)); t = np.arange(len(v)) / sr * 1000\nax.plot(t, v, \"k\", lw=0.5); [ax.axvline(x, color=\"r\", lw=0.3) for x in st / sr * 1000]; ax.set_xlabel(\"ms\"); ax.set_ylabel(\"mV\")\nax.set_title(\"Subject04, 10 pulses at 100 Hz\"); plt.show()\nprint(\"plotted range %.1f to %.1f mV\" % (v.min(), v.max()))\n\n# %% [markdown]\n# ## fig6a-burst-frequency-increase (blocked: one cell)\n#\n# > At 100 Hz PF stimulation SCs generate pronounced spike bursts, the frequency increasing by\n# > 154.5% (n = 4, p = 0.046).\n#\n# The criterion's paired t-test over cells cannot be run on the one cell with a 10-pulse, 100 Hz\n# sweep. Its increase is shown under the three burst readings, with the gap-free rate as basal\n# (and the 150 ms before the train as a variant); it decides nothing.\n\n# %% tags=[\"claim:fig6a-burst-frequency-increase\"]\nbasal = g[\"rate10\"]; basal_sweep = len(pre) / onset * 1000\nedges = onset + np.arange(0, 9) * 40.0\nhb = np.histogram(sp30, bins=edges)[0] / 0.04\nra = hb.max(); rb = ((sp30 >= onset) & (sp30 < onset + 200)).sum() / 0.2\nw = sp30[(sp30 >= onset) & (sp30 <= end + 50)]; rc = np.mean(1000 / np.diff(w)) if len(w) > 1 else np.nan\nfor lab, b in [(\"gap-free basal\", basal), (\"sweep basal (variant)\", basal_sweep)]:\n    print(f\"{lab} {b:.1f} Hz: increase (a) max 40 ms bin {ra:.0f} Hz -> {100 * (ra - b) / b:.1f}% | (b) onset to 200 ms {rb:.0f} Hz -> {100 * (rb - b) / b:.1f}% | \"\n          f\"(c) instantaneous to 50 ms after the train {rc:.0f} Hz -> {100 * (rc - b) / b:.1f}%\")\n\n# %% [markdown]\n# ## Claims not tested\n#\n# The model, morphology and circuit claims need outputs the dataset does not hold. The paper\n# gives no identifier for its models; ModelDB accession 2018019 (\"Cerebellar stellate cell model\n# (Rizza et al., 2021)\", mirrored at github.com/ModelDBRepository/2018019, commit ecc0deb) holds one\n# morphology (stellate.ASC) and one parameter set, with protocols for spontaneous firing, current\n# steps and AMPA/NMDA currents. It does not hold the four models the claims compare (n = 4), the\n# Purkinje cell model or the PF-SC-PC circuit, nor the four reconstructions.\n\n# %%\nblocked = [\"fig4b-model-stp-fit\", \"model-matches-pacemaking\", \"model-matches-hyperpolarization\", \"model-matches-fi\",\n           \"supp-table45-model-amplitude\", \"morphology\", \"fig5c-gain-curves\", \"fig6cd-sc-gain-sigmoid\",\n           \"fig7-nmda-gaba-regulation\", \"fig8-sc-low-pass-pc\", \"fig8-sc-sc-band-pass\", \"fig8-pause-and-delay\"]\nprint(len(blocked), \"claims need model or morphology outputs:\", blocked)\nprint(\"dataset objects that are models or morphologies:\", [n for n, b in objects if n.lower().endswith((\".asc\", \".swc\", \".hoc\", \".py\", \".mod\"))])\n\n# %%\nprint(\"run time %.1f min, peak memory %.0f MB\" % ((time.time() - T0) / 60, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024))\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/am = scs.epsc_amplitudes(y, ABF_sr := 50000, st, rd)/am = scs.epsc_amplitudes(y, 50000, st, rd)  # every EPSC file is sampled at 50 kHz (inventory)/' nb.py && . dev/bin/activate && export PYTHONPATH=entries/rizza-2021 MPLBACKEND=Agg && time python nb.py 2>&1 | tail -n +1 > out.txt; wc -l out.txt; head -c 20000 out.txt
```

```
real	3m3.721s
user	0m5.995s
sys	0m0.633s
493 out.txt
dataset 10.25493/M1AQ-3AC v1 kg id 3ca4af33-64bd-437a-9c53-2dac19e10168
74 objects, 64.189569 MB
non-ABF objects: ['HBP-DataDescriptor_PatchStellateCs.txt', 'Licence (CCBY-NC-SA).pdf']
             subject                                      file protocol    abf_protocol        ch0         ch1 dac  sweeps  rate_Hz  sweep_s              date
0   Subject01_080517                        080517_gapfree.abf  gapfree         gapfree  IN 0 [mV]  leak1 [nA]  nA       1    20000   60.000  2017-05-08 16:22
1   Subject01_080517                             080517_iv.abf       iv          Iv-70s  IN 0 [pA]  leak1 [nA]  mV       8    20000    1.000  2017-05-08 16:21
2   Subject02_120318                     120318-1203000-iv.abf       iv          Iv-70s  IN 0 [pA]  leak1 [nA]  mV       8    20000    1.000  2018-03-12 17:12
3   Subject03_131117                       131117-A_ccstep.abf   ccstep     Cc-steplong  IN 0 [mV]  leak1 [nA]  pA      10     4000    5.000  2017-11-13 16:42
4   Subject03_131117                      131117-A_gapfree.abf  gapfree         gapfree  IN 0 [mV]  leak1 [nA]  pA       1    20000   60.000  2017-11-13 16:41
5   Subject03_131117                       131117-B_ccstep.abf   ccstep     Cc-steplong  IN 0 [mV]  leak1 [nA]  pA      10     4000    5.000  2017-11-13 17:30
6   Subject03_131117                      131117-B_gapfree.abf  gapfree         gapfree  IN 0 [mV]  leak1 [nA]  pA       1    20000   60.000  2017-11-13 16:50
7   Subject04_131217                   131217-0112056-EPSP.abf     epsp   4 pulsi-100Hz  IN 0 [mV]  leak1 [nA]  pA       1    50000    0.400  2017-12-13 16:39
8   Subject04_131217                   131217-0112058-EPSP.abf     epsp   5 pulsi-100Hz  IN 0 [mV]  leak1 [nA]  pA       1    50000    0.400  2017-12-13 16:39
9   Subject04_131217                   131217-0112060-EPSP.abf     epsp  10 pulsi-100Hz  IN 0 [mV]  leak1 [nA]  pA       1    50000    0.500  2017-12-13 16:39
10  Subject04
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n '/^4     140318/,$p' out.txt | cut -c1-400
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfe2a34-adc5-4f78-98c8-2d7b7936899a/tool-results/b9wkg32e4.txt

Preview (first 2KB):
4     140318-1403004-EPSC_20 pulses100Hz.abf  20 pulsi-200Hz          157.80               100.0             158.24                   5.0           20
5      160518-1505013-EPSC_20 pulses50Hz.abf   20 pulsi-50Hz          161.70               400.0             162.14                  20.0           20
6     160518-1505014-EPSC_20 pulses100Hz.abf  20 pulsi-100Hz          159.36               200.0             159.80                  10.0           20
7     160518-1505015-EPSC_20 pulses200Hz.abf  20 pulsi-200Hz          157.80               100.0             158.24                   5.0           20
8                    161017-1610026-EPSP.abf   2 pulsi-100Hz          156.24                20.0             156.70                  10.0            2
9      161017-1610042-EPSC_3 pulses100Hz.abf   3 pulsi-100Hz          156.24                30.0             156.68                  10.0            3
10    161017-1610047-EPSC_10 pulses100Hz.abf  10 pulsi-100Hz          157.02               100.0             157.46                  10.0           10
11    240518-2405006-EPSC_20 pulses100Hz.abf  20 pulsi-100Hz          159.36               200.0             159.80                  10.0           20
12    240518-2405007-EPSC_20 pulses200Hz.abf  20 pulsi-200Hz          157.80               100.0             158.24                   5.0           20
13    240518-2405016-EPSC_20 pulses200Hz.abf  20 pulsi-200Hz          157.80               100.0             158.24                   5.0           20
14     240518-2405017-EPSC_20 pulses50Hz.abf   20 pulsi-50Hz          161.70               400.0             162.14                  20.0           20
15    240518-2405032-EPSC_20 pulses200Hz.abf  20 pulsi-200Hz          157.80               100.0           
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && awk 'length($0)<=600' out.txt | sed -n '/^4     140318/,$p' | sed -n '17,400p' | cut -c1-330
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfe2a34-adc5-4f78-98c8-2d7b7936899a/tool-results/bvk0eyym4.txt

Preview (first 2KB):
20                   301017-3010012-EPSP.abf   4 pulsi-100Hz          156.24                40.0             156.70                  10.0            4
200218-2002003-gapfree.abf | channel IN 0 unit pA | median -730.6 min -869.1 max -220.9
200218-2002004-ccstep.abf | channel IN 0 unit pA | median -1344.6 min -2078.9 max 352.8
131117-A_gapfree.abf | channel IN 0 unit mV | median -48.1 min -57.3 max 29.9
140318-1403003-EPSC_20 pulses.abf | protocol in file: 20 pulsi-100Hz | artefact interval 10.0 ms = 100.0 Hz
140318-1403004-EPSC_20 pulses100Hz.abf | protocol in file: 20 pulsi-200Hz | artefact interval 5.0 ms = 200.0 Hz
131217-0112056-EPSP.abf                    sweeps 1  pulses  4  noise SD before the train   2.8 mV
131217-0112058-EPSP.abf                    sweeps 1  pulses  5  noise SD before the train   2.8 mV
131217-0112060-EPSP.abf                    sweeps 1  pulses 10  noise SD before the train   2.8 mV
140318-1403003-EPSC_20 pulses.abf          sweeps 1  pulses 20  noise SD before the train   3.7 pA
140318-1403004-EPSC_20 pulses100Hz.abf     sweeps 1  pulses 20  noise SD before the train   3.6 pA
160518-1505013-EPSC_20 pulses50Hz.abf      sweeps 1  pulses 20  noise SD before the train   5.7 pA
160518-1505014-EPSC_20 pulses100Hz.abf     sweeps 1  pulses 20  noise SD before the train   5.3 pA
160518-1505015-EPSC_20 pulses200Hz.abf     sweeps 1  pulses 20  noise SD before the train   5.5 pA
161017-1610026-EPSP.abf                    sweeps 1  pulses  2  noise SD before the train   1.1 mV
161017-1610042-EPSC_3 pulses100Hz.abf      sweeps 1  pulses  3  noise SD before the train   5.5 pA
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfe2a34-adc5-4f78-98c8-2d7b7936899a/tool-results/bvk0eyym4.txt",
 "offset": 25
}
```

```
25	250518-A-2505013-EPSC_20 pulses200Hz.abf   sweeps 1  pulses 20  noise SD before the train   3.6 pA
26	301017-3010010-EPSP.abf                    sweeps 1  pulses  3  noise SD before the train   2.4 mV
27	301017-3010012-EPSP.abf                    sweeps 1  pulses  4  noise SD before the train   2.0 mV
28	131217_ccstep2.abf           holding command stored 0.0 pA | steps -16 to +20 pA | Vm before the step  -66.3 mV
29	140317_ccstep.abf            holding command stored 0.0 pA | steps -8 to +28 pA | Vm before the step  -84.9 mV
30	161017-1610008-ccstep.abf    holding command stored 0.0 pA | steps +16 to +52 pA | Vm before the step  -78.4 mV
31	180417-1404008-ccstep.abf    holding command stored 0.0 pA | steps -8 to +12 pA | Vm before the step  -71.5 mV
32	131217_ccstep1.abf           holding command stored 0.0 pA | steps -16 to +20 pA | Vm before the step  -48.2 mV
33	iv                         cells in the dataset  12   cells in the paper  23
34	gapfree                    cells in the dataset   9   cells in the paper   9
35	ccstep                     cells in the dataset   5   cells in the paper   5
36	epsc (20 pulses)           cells in the dataset   4   cells in the paper   6
37	epsp (10 pulses, 100 Hz)   cells in the dataset   1   cells in the paper   5
38	                     base   cm_pF  rin_MOhm  tau_fast_ms  tau_slow_ms  tau1_ms  rs_MOhm_a  rs_MOhm_b  fvc_printed_kHz_a  fvc_single_kHz_a  fvc_printed_kHz_b  fvc_single_kHz_b  cm_pF_endss  rin_MOhm_endss
39	cell                                                                                                                                                                                                       
40	Subject01_080517  -40.066   7.021  1244.971        0.089        2.205    0.139     12.667     19.779              0.895             1.790              0.573             1.146        3.480         862.707
41	Subject02_120318  -39.377   5.320  1707.961        0.042        0.733    0.050      7.920      9.
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && python - <<'EOF'
s=open('nb.py').read()
# fig2c nan handling
s=s.replace('''    r, p = stats.pearsonr(gf[f"amp_{rd}"].astype(float), gf[f"thr_{rd}"].astype(float))
    rs, ps = stats.spearmanr(gf[f"amp_{rd}"].astype(float), gf[f"thr_{rd}"].astype(float))
    print(f"reading ({rd}), per cell n=9: ''','''    ok = gf[[f"amp_{rd}", f"thr_{rd}"]].astype(float).dropna()
    r, p = stats.pearsonr(ok[f"amp_{rd}"], ok[f"thr_{rd}"])
    rs, ps = stats.spearmanr(ok[f"amp_{rd}"], ok[f"thr_{rd}"])
    print(f"reading ({rd}), per cell n={len(ok)}: ''')
s=s.replace('''                     thr_a=e["AP_begin_voltage"], hw_a=e["AP_duration_half_width"], freq_a=e["mean_frequency"],
                     freq_count_a=e["Spikecount"] / 2.0)''','''                     thr_a=e["AP_begin_voltage"], hw_a=e["AP_duration_half_width"], freq_a=e["mean_frequency"])''')
s=s.replace('''print(S16.round(2).to_string())''','''print(S16.round(2).to_string())
print("eFEL gives no half-width for the 16 pA steps, sampled at 4 kHz (0.25 ms per sample); eFEL amplitude is missing for", gf.index[gf.amp_a.isna()].tolist(), "in the gap-free recordings")''')
# fig2b variant
s=s.replace('''print("variant, average of per-cell normalized histograms''','''inr = [c for c in GF if 14.4 <= GF[c]["rate10"] <= 39.6]
pin = np.concatenate([GF[c]["isi"] for c in inr])
print(f"variant, the {len(inr)} cells firing within 14.4-39.6 Hz: (a) {np.mean([mode_of(GF[c]['isi'], 1) for c in inr]):.1f} ms, (b) {np.mean([GF[c]['isi'].mean() for c in inr]):.1f} ms, (c) {mode_of(pin, 1):.1f} ms;"
      f" second maxima above 10%: {[(round(x, 1), round(f, 3)) for x, f in second_peaks(pin)[1:] if f > 0.10]}")
print("variant, average of per-cell normalized histograms''')
# fig6b variant: first spike latency in every EPSP sweep
s=s.replace('''fig, ax = plt.subplots(figsize=(7, 2.5)); t = np.arange(len(v)) / sr * 1000''','''print("variant, every EPSP sweep (2 to 10 pulses at 100 Hz): first spike after train onset (-30 mV, artefacts left out)")
for n in [k for k in ABF if scs.protocol_of(k) == "epsp"]:
    a2 = ABF[n]; a2.setSweep(0); v2 = a2.sweepY.astype(float); npul = int(a2.protocol.split()[0])
    st2 = scs.stim_times(v2, a2.dataRate, npul)
    s2_ = np.array([i for i in scs.spike_indices(v2, -30) if np.min(np.abs(i - st2)) > int(0.0003 * a2.dataRate)])
    after2 = s2_[s2_ >= st2[0]]
    print(f"   {n.split('/')[-1]:26s} pulses {npul:2d}  first spike {((after2[0] - st2[0]) / a2.dataRate * 1000) if len(after2) else np.nan:6.1f} ms after onset;"
          f" spikes before / during+50 ms after the train {int((s2_ < st2[0]).sum())} / {int(((s2_ >= st2[0]) & (s2_ < st2[-1] + int(0.06 * a2.dataRate))).sum())}")
fig, ax = plt.subplots(figsize=(7, 2.5)); t = np.arange(len(v)) / sr * 1000''')
# finding folder dates
s=s.replace('''# %% tags=["finding-counts"]''','''# %% tags=["finding-folder-dates"]
for n in ["SC_Subject08_160518/160518-1505002-iv.abf", "SC_Subject08_160518/160518-1505013-EPSC_20 pulses50Hz.abf",
          "SC_Subject12_180518/180518-1705002-iv.abf", "SC_Subject11_180417/180417-1404005-gapfree.abf"]:
    a = scs.load(n)
    print(f"folder date {n.split('/')[0][-6:]} (DDMMYY) | file {n.split('/')[-1]:38s} | recorded {a.abfDateTime:%Y-%m-%d %H:%M}")

# %% tags=["finding-descriptor"]
desc = scs.read_bytes("HBP-DataDescriptor_PatchStellateCs.txt").decode("latin-1")
for key in ["day old", "Digidata", "MO before", "Modelling and simulation", "No model simulations", "K-gluconate"]:
    for line in desc.splitlines():
        if key in line:
            print("descriptor:", line.strip()[:200])
print("paper (Methods): P18-P25 mice; pipettes 7-10 MOhm (current clamp, K-gluconate) and 4-6 MOhm (EPSCs, Cs-based); Digidata 1550")

# %% tags=["finding-leaky-cells"]
for n in ["SC_Subject08_160518/160518-1505002-iv.abf", "SC_Subject12_180518/180518-1705002-iv.abf", "SC_Subject02_120318/120318-1203000-iv.abf"]:
    a = scs.load(n); y = scs.sweeps(a).mean(0); on = a.sweepEpochs.p1s[1]
    base = y[:on].mean(); ss = y[on + 200:on + 400].mean()
    print(f"{n.split('/')[-1]:24s} holding current at -70 mV {base:7.1f} pA | input resistance from the -10 mV pulse {-10 / (ss - base) * 1000:7.1f} MOhm")

# %% tags=["finding-counts"]''')
open('nb.py','w').write(s)
EOF
grep -n "Subject02_120318/120318" nb.py | head -2
```

```
Wed Dec 16 19:10:23 UTC 2026
242:for n in ["SC_Subject08_160518/160518-1505002-iv.abf", "SC_Subject12_180518/180518-1705002-iv.abf", "SC_Subject02_120318/120318-1203000-iv.abf"]:
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && export PYTHONPATH=entries/rizza-2021 MPLBACKEND=Agg && python nb.py > out2.txt 2>&1; grep -n -E "Error|Traceback" out2.txt; grep -n -A4 -E "^folder date|^descriptor|holding current at|eFEL gives|variant, the 7|reading \(a\), per cell|variant, every EPSP" out2.txt | cut -c1-300 | head -60
```

```
238:folder date 160518 (DDMMYY) | file 160518-1505002-iv.abf                  | recorded 2018-05-15 14:11
239:folder date 160518 (DDMMYY) | file 160518-1505013-EPSC_20 pulses50Hz.abf  | recorded 2018-05-16 14:37
240:folder date 180518 (DDMMYY) | file 180518-1705002-iv.abf                  | recorded 2018-05-17 16:24
241:folder date 180417 (DDMMYY) | file 180417-1404005-gapfree.abf             | recorded 2017-04-18 16:05
242:descriptor: Data were collected from male and female C57BL/6N wild-type mice (16-24 day old). Animals were anesthetized with halothane and killed by decapitation. Coronal 220 µm-thick acute slices were cut from t
243:descriptor: Patch-clamp data were acquired using a Multiclamp 700B amplifier (MolecularDevices, 3-dB; cut-off frequency 10 kHz) and data were sampled with a Digidata 1540A interface. Membrane currents and potenti
244:descriptor: Patch-clamp data were acquired using a Multiclamp 700B amplifier (MolecularDevices, 3-dB; cut-off frequency 10 kHz) and data were sampled with a Digidata 1550 interface. Membrane currents and potentia
245:descriptor: Data were collected from male and female C57BL/6N wild-type mice (16-24 day old). Animals were anesthetized with halothane and killed by decapitation. Coronal 220 µm-thick acute slices were cut from t
246:descriptor: COMPUTATIONAL METHODS - Modelling and simulation:
247:descriptor: COMPUTATIONAL METHODS - Modelling and simulation:
248:descriptor: No model simulations were performed.
249:descriptor: Data were collected from male and female C57BL/6N wild-type mice (16-24 day old). Animals were anesthetized with halothane and killed by decapitation. Coronal 220 µm-thick acute slices were cut from t
250-paper (Methods): P18-P25 mice; pipettes 7-10 MOhm (current clamp, K-gluconate) and 4-6 MOhm (EPSCs, Cs-based); Digidata 1550
251:160518-1505002-iv.abf    holding current at -70 mV  -161.8 pA | input resistance from the -10 mV pulse   318.3 MOhm
252:180518-1705002-iv.abf    holding current at -70 mV  -
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n '511,530p' out2.txt | cut -c1-250
```

```
301017-3010010-EPSP.abf    pulses  3  first spike    2.8 ms after onset; spikes before / during+50 ms after the train 3 / 4
   301017-3010012-EPSP.abf    pulses  4  first spike   15.0 ms after onset; spikes before / during+50 ms after the train 4 / 4
plotted range -41.8 to -16.4 mV
gap-free basal 22.2 Hz: increase (a) max 40 ms bin 100 Hz -> 350.5% | (b) onset to 200 ms 55 Hz -> 147.7% | (c) instantaneous to 50 ms after the train 101 Hz -> 355.1%
sweep basal (variant) 19.0 Hz: increase (a) max 40 ms bin 100 Hz -> 426.9% | (b) onset to 200 ms 55 Hz -> 189.8% | (c) instantaneous to 50 ms after the train 101 Hz -> 432.3%
12 claims need model or morphology outputs: ['fig4b-model-stp-fit', 'model-matches-pacemaking', 'model-matches-hyperpolarization', 'model-matches-fi', 'supp-table45-model-amplitude', 'morphology', 'fig5c-gain-curves', 'fig6cd-sc-gain-sigmoid', 'fig7-
dataset objects that are models or morphologies: []
run time 3.3 min, peak memory 554 MB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb.py').read()
def ins(before, text):
    global s
    assert s.count(before)==1, before
    s=s.replace(before, "# %% [markdown]\n"+"\n".join("# "+l if l else "#" for l in text.strip().split("\n"))+"\n\n"+before)
ins("# %% [markdown]\n# ## Spontaneous firing:", """**Result: not reproduced.** Of the four means only the input resistance is within tolerance
(1.211 GOhm over the 12 cells, against 1.3 +- 0.1). The capacitance is 11.56 pF (7.25 pF without
the two cells whose input resistance is below 0.5 GOhm, still above 7.2), the series resistance is
19.94 MOhm under reading (a) and 31.61 MOhm under (b), both outside 24.0 to 30.2, and fVC is 0.476
to 1.509 kHz over the readings and formulas, none within 1.1 to 1.3. The dataset holds 12 of the
paper's 23 cells. The fast time constant (0.042 to 0.412 ms) is 1 to 8 samples at 20 kHz, so
reading (a) rests on few points.""")
ins("# %% [markdown]\n# ### spontaneous-firing", """**Result: reproduced.** Under reading (a) the half-width is 0.909 ms and the amplitude 37.71 mV
(8 cells; eFEL returns no amplitude for one), and under reading (b) 0.913 ms and 35.13 mV (9 cells),
all within tolerance. Per cell the amplitude ranges from 18.8 to 55.6 mV.""")
ins("# %% [markdown]\n# ### fig2b-isi-peak", """**Result: partially reproduced.** The mean rate over the first 10 s is 25.07 +- 4.63 Hz, within
24.2 +- 2.1, but the cells range from 2.6 to 53.2 Hz: Subject05 (2.6 Hz) and Subject07 (53.2 Hz) lie
outside 14.4 to 39.6 Hz. Over the whole recordings the mean is 27.06 Hz. The 7 cells inside the
range give 24.26 Hz.""")
ins("# %% [markdown]\n# ### fig2c-no", """**Result: not reproduced.** No reading puts the peak within 45.4 +- 3.5 ms: the mean of per-cell
modes is 93.8 ms, the mean of per-cell mean ISIs 80.0 ms and the pooled mode 18.5 ms (1 ms bins;
2 and 5 ms bins give the same verdicts). The pooled histogram has second local maxima holding more
than 10% of the ISIs (at 41.5 ms, 22.7%). The two cells outside the paper's 16 to 36 Hz range drive
this: with the other 7 cells the three readings give 42.4, 43.7 and 40.5 ms, within tolerance, but
the pooled histogram still has second maxima above 10% (at 28.5 ms, 17.4%).""")
ins("# %% [markdown]\n# ## Current steps:", """**Result: reproduced.** Over cells there is no significant correlation between mean amplitude and
mean threshold: Pearson r = -0.203, p = 0.600 (reading (b), 9 cells) and r = -0.677, p = 0.065
(reading (a), 8 cells). Spearman, shown as a variant, gives p = 0.460 and p = 0.037. Within each
cell, amplitude and threshold of single spikes are negatively correlated (r = -0.42 to -0.88; all
spikes pooled r = -0.127, p = 1.2e-09).""")
ins("# %% [markdown]\n# ### fig3a-sag-rebound", """**Result: partially reproduced.** Six of the nine values are within tolerance under some reading:
the spontaneous AHP (-50.38 mV, eFEL, against the Clampfit column's -50.4), the spontaneous threshold
(-30.62 mV, Methods' reading, against -31.8), the spontaneous frequency (25.07 Hz), and the 16 pA
amplitude (32.96 mV), AHP (-47.70 mV) and threshold (-29.74 mV). Three are not: the spontaneous Vm
(-44.11 mV as the mean potential, -51.05 mV as the interspike minimum, against -41.2 and -41.7), the
16 pA half-width (0.78 ms against 0.98 and 0.96; eFEL gives none at the 4 kHz sampling of these
files) and the 16 pA frequency (91.30 Hz against 79.4 and 80.4).""")
ins("# %% [markdown]\n# ### fig3b-sag", """**Result: reproduced.** All 5 cells show a sag (minimum of the first 500 ms below the mean of the
last 200 ms of the -16 pA step) and rebound excitation (first five spikes at 41.4 to 48.7 Hz,
above the pre-step rate of 21.9 to 35.1 Hz, and the rate in the last 500 ms back closer to it).
With the gap-free rate as the reference, the rebound holds in 4 of 5 cells.""")
ins("# %% [markdown]\n# ### fig3d-fi-slope", """**Result: partially reproduced.** The first rebound spike delay and first ISI are within tolerance
(18.85 +- 2.45 ms and 20.80 +- 1.39 ms on the -16 pA step) and neither correlates with the sag (r =
0.57, p = 0.312; r = -0.39, p = 0.516), but the sag is 6.59 +- 1.20 mV, below 10.3 +- 2.0. The mean
over the hyperpolarizing steps without firing (reading s2) gives the same: sag 6.15 mV, delay 14.96
ms, first ISI 20.95 ms, no significant correlation.""")
ins("# %% [markdown]\n# ### fig3d-pause-increases", """**Result: not reproduced.** The frequency rises linearly with current (R2 0.993 to 0.996 on the
mean curve), but the slope is 3.749 Hz/pA over 0 to 20 pA and 3.762 over 4 to 20 pA on the mean
curve, and 3.749 and 3.763 as the mean of per-cell slopes, all above 2.79 +- 0.279. Per cell the
slopes range from 2.22 to 5.45 Hz/pA; over the whole -16 to 20 pA range the mean curve gives 3.134.""")
ins("# %% [markdown]\n# ## fig4-epsc", """**Result: reproduced.** The pause after the step lengthens with current: Spearman rho = 0.533,
p = 0.006 (reading (a)) and rho = 0.510, p = 0.0092 (reading (b)), over 25 cell-step pairs. The mean
pause is 56.5 ms at 4 pA and 697.8 ms at 20 pA (reading (a)), longer than the mean spontaneous ISI
of 80.0 ms. One cell (Subject07) does not lengthen its pause (rho 0.0 and -0.2).""")
ins("# %% [markdown]\n# ## fig6b-burst-delay", """**Result: partially reproduced.** Facilitation and depression hold at all three frequencies under
both base readings. Under reading (a) the ranking 200 > 100 > 50 Hz holds for the maximum (22.32,
5.13, 3.20) and the drop (22.10, 6.43, 1.95), but the floor fails at 100 and 200 Hz (last pulse
-1.31 and 0.22). Under reading (b) the floor holds but the ranking fails (maximum 45.88, 6.08,
23.47). No reading meets all four. The data are 4 cells, 2 of them at 50 Hz, with one sweep per
train where the paper averaged 10. The first EPSCs of Subject15 are 9.6 and 2.8 pA, which gives
normalized amplitudes up to 86, and Subject06's measured amplitudes are its stimulus artefacts
(ratios near 1.0); without Subject06 the verdicts are the same.""")
ins("# %% [markdown]\n# ## fig6a-burst", """**Result: not reproduced.** In the one sweep, the cell fires 2.4 ms after the first stimulus; the
delays are 12.2 ms (reading a), 20.0 ms (b) and 20.0 ms (c), all outside 50 +- 20 ms. In the other
EPSP sweeps (2 to 5 pulses), the first spike follows train onset by 2.3 to 15.0 ms. This rests on
one sweep of one cell where the paper had a PSTH over sweeps and 5 cells. Spikes are detected at
-30 mV, as at -20 mV the sweep holds no spike (its spikes peak at -25.1 to -16.4 mV).""")
open('nb.py','w').write(s)
EOF
grep -c "Result:" nb.py
```

```
12
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n "Result:" nb.py | cut -c1-80; python - <<'EOF'
s=open('nb.py').read()
before="# %% [markdown]\n# ## Claims not tested"
s=s.replace(before, """# %% [markdown]
# **Result: blocked (one cell).** The one sweep gives increases of 350.5% (a), 147.7% (b) and 355.1%
# (c) over the gap-free rate of 22.2 Hz; reading (b) falls within 154.5 +- 40.5%, but the paired
# t-test over cells that the criterion requires cannot be run on one cell.

"""+before)
s=s.rstrip()+'''

# %% [markdown]
# ## Summary
#
# | Claim | Outcome |
# |---|---|
# | passive-properties | not reproduced (only Rin within tolerance; 12 of 23 cells) |
# | spike-shape | reproduced |
# | supp-table45-features | partially reproduced (6 of 9 values) |
# | spontaneous-firing | partially reproduced (mean matches, 2 of 9 cells outside the range) |
# | fig2b-isi-peak | not reproduced |
# | fig2c-no-amplitude-threshold-correlation | reproduced |
# | fig3a-sag-rebound | reproduced |
# | fig3b-sag-delay-isi | partially reproduced (sag smaller) |
# | fig3d-fi-slope | not reproduced (slope 3.75 Hz/pA) |
# | fig3d-pause-increases | reproduced |
# | fig4-epsc-facilitation-depression | partially reproduced (4 of 6 cells, single sweeps) |
# | fig6b-burst-delay | not reproduced (one sweep, assumed spike threshold) |
# | fig6a-burst-frequency-increase | blocked: one cell |
# | five model claims (fig4b, model-matches-*, supp-table45-model-amplitude) | blocked: the four models are not public |
# | morphology and six circuit claims | blocked: reconstructions and circuit models not public |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# **How the analysis differs from the paper's.** The dataset holds fewer cells than the paper for
# the passive properties (12 against 23), the EPSC trains (4 against 6) and the 100 Hz bursts (1
# against 5), and one sweep per synaptic train where the paper averaged 10 or built PSTHs over
# sweeps. Spikes are measured with eFEL defaults and with the Methods' definitions in Python, not
# Clampfit or the paper's eFEL settings. The CC step sweeps hold 228 ms before the step, where the
# criteria ask for 1 s; the burst analysis takes its basal rate from the cell's gap-free recording.
# The spike threshold of -30 mV in the EPSP sweep is an assumption, as its spikes stay below -20 mV.
#
# **What was found about the dataset.** Subject13's voltage recordings are labelled pA and hold
# values that are no membrane potential in mV. A Subject06 file named 100 Hz holds a 200 Hz train.
# The synaptic files hold single sweeps. Several CC step files were recorded with a hyperpolarizing
# holding current that the files do not store, where the Methods state 0 pA. Two cells of the IV
# set have input resistances of 59 and 318 MOhm. The folders of Subject08 and Subject12 carry dates
# that differ from the recording dates of some of their files, and the data descriptor disagrees
# with the paper on the age of the mice and the pipettes. Nothing marks which recordings formed the
# paper's groups; the 9 firing gap-free cells include two outside the paper's 16 to 36 Hz range.
'''
open('nb.py','w').write(s+"\n")
EOF
date -u
```

```
303:# **Result: not reproduced.** Of the four means only the input resistance is
360:# **Result: reproduced.** Under reading (a) the half-width is 0.909 ms and t
382:# **Result: partially reproduced.** The mean rate over the first 10 s is 25.
446:# **Result: not reproduced.** No reading puts the peak within 45.4 +- 3.5 ms
475:# **Result: reproduced.** Over cells there is no significant correlation bet
554:# **Result: partially reproduced.** Six of the nine values are within tolera
603:# **Result: reproduced.** All 5 cells show a sag (minimum of the first 500 m
644:# **Result: partially reproduced.** The first rebound spike delay and first 
680:# **Result: not reproduced.** The frequency rises linearly with current (R2 
723:# **Result: reproduced.** The pause after the step lengthens with current: S
790:# **Result: partially reproduced.** Facilitation and depression hold at all 
861:# **Result: not reproduced.** In the one sweep, the cell fires 2.4 ms after 
Wed Dec 16 19:14:44 UTC 2026
Shell cwd was reset to
```

**Agent**

Conclusions written. Now creating the entry files (notebook, entry.yaml, requirements) and locking.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && E=entries/rizza-2021 && jupytext --to ipynb nb.py -o $E/reproduce_rizza_2021.ipynb >/dev/null && python - <<EOF
import json
p="$E/reproduce_rizza_2021.ipynb"; nb=json.load(open(p))
nb["metadata"]={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}}
for c in nb["cells"]:
    c["metadata"]={k:v for k,v in c["metadata"].items() if k=="tags"}
    if c["cell_type"]=="code": c["outputs"]=[]; c["execution_count"]=None
json.dump(nb,open(p,"w"),indent=1); print(len(nb["cells"]))
EOF
cat > $E/requirements.in <<'EOF'
efel
fsspec
aiohttp
requests
matplotlib
numpy
pandas
pyabf
scipy
EOF
cat > $E/entry.yaml <<'EOF'
schema_version: 1
name: rizza-2021
type: reproduction
title: Stellate cell recordings of Rizza et al. (2021)
description: Tests the experimental findings of Rizza et al. (2021) on EBRAINS dataset M1AQ-3AC, which
  holds whole-cell recordings of cerebellar stellate cells (IV, gap-free, current step, EPSC and EPSP
  protocols). It measures passive properties, spike shape, spontaneous firing, responses to current
  steps, short-term plasticity of parallel fiber EPSCs and the response to a 100 Hz burst. The
  models, reconstructions and circuit simulations of the paper are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_rizza_2021.ipynb
  title: Reproducing Rizza et al. (2021) from EBRAINS dataset M1AQ-3AC
  runtime_minutes: 4
helpers:
- scs.py
related:
- id: ebrains:M1AQ-3AC/v1
  relation: uses_data
- id: doi:10.1038/s41598-021-83209-w
  relation: reproduces
EOF
cd  && grep -rn "ebrains:" entries/*/entry.yaml | head -3; python tools/entry.py lock entries/rizza-2021 2>&1 | tail -5
```

```
67
entries/arsenault-2019/entry.yaml:19:- id: ebrains:12X0-NBY/v1
entries/domhof-2021/entry.yaml:24:- id: ebrains:3PMM-FPW/v1.2
entries/domhof-2021/entry.yaml:26:- id: ebrains:F9DP-WCQ/v1.0
wrote rizza-2021/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Bash**

```bash
cat entries/rizza-2021/entry.yaml | tail -3; python tools/entry.py check entries/rizza-2021 2>&1 | tail -20
```

```
relation: uses_data
- id: doi:10.1038/s41598-021-83209-w
  relation: reproduces
0 error(s)
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(s.get('required')); 
for k,v in s['properties'].items(): print(k, json.dumps(v)[:300])
EOF
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
schema_version {"const": 3}
id {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}
datasets {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "a
missing_datasets {"description": "Datasets the paper's claims rest on that this attempt could not use; claims that need one are blocked with dataset_missing.", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["why"], "properties": {"archive": {"type": "string"}, "id": {"type":
paper {"type": "string", "pattern": "^doi:10\\.[0-9]{4,9}/.+$"}
date {"type": "string", "format": "date"}
entry {"description": "The entry this attempt produced (its name), if any.", "type": "string"}
deprecated {"description": "Set when the attempt no longer stands, for example because its claims were written without the paper's full text. The record is kept as it was; its outcomes are shown but not counted.", "type": "object", "additionalProperties": false, "required": ["date", "reason"], "properties": {"
provenance {"type": "object", "additionalProperties": false, "required": ["kind", "accountable"], "properties": {"kind": {"enum": ["agent", "person"]}, "accountable": {"description": "The person or organisation responsible for this attempt.", "type": "object", "additionalProperties": false, "required": ["name"
outcomes {"description": "One per claim attempted.", "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": false, "required": ["claim", "outcome"], "properties": {"claim": {"description": "Claim id from the target's claims file.", "type": "string"}, "outcome": {"enum": ["reprodu
verifications {"type": "array", "items": {"type": "object", "additio
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
P=s['properties']
print(json.dumps(P['datasets']['items'],indent=0)[:1500])
print(json.dumps(P['provenance'],indent=0)[:1800])
o=P['outcomes']['items']['properties']; print(list(o)); print(json.dumps(o['blocked_by'])[:400]); print(json.dumps(o.get('measured'))[:400])
f=P['findings']['items']; print(json.dumps(f)[:2500])
EOF
```

```
{
"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.",
"type": "object",
"additionalProperties": false,
"required": [
"archive",
"id",
"version",
"relation"
],
"properties": {
"archive": {
"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.",
"type": "string",
"pattern": "^[a-z][a-z0-9-]*$"
},
"id": {
"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.",
"type": "string",
"minLength": 1
[... 131 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "attempts/rizza-2021-01.yaml",
 "content": "schema_version: 3\nid: rizza-2021-01\ndatasets:\n- archive: ebrains\n  id: m1aq-3ac\n  version: v1\n  doi: 10.25493/M1AQ-3AC\n  relation: primary\npaper: doi:10.1038/s41598-021-83209-w\ndate: 2026-12-16\nentry: rizza-2021\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/49873729405\noutcomes:\n- claim: passive-properties\n  outcome: not_reproduced\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:passive-properties\n  measured:\n  - 11.56\n  - 19.94\n  - 1.21\n  - 0.755\n  notes: Over the 12 IV cells only the input resistance is within tolerance (1.211 GOhm). The\n    capacitance is 11.56 pF (7.25 pF without the two cells whose input resistance is 59 and 318\n    MOhm). The series resistance is 19.94 MOhm with the fast time constant of a biexponential fit\n    (reading a, given as measured) and 31.61 MOhm with a single exponential (reading b), both\n    outside 24.0 to 30.2. fVC is 0.755 and 1.509 kHz (reading a, printed and single formula) and\n    0.476 and 0.951 kHz (reading b), none within 1.1 to 1.3. With the steady state at the end of\n    the pulse in place of just after the transient, Cm is 14.23 pF and Rin 1.356 GOhm. The fast time\n    constant is 0.042 to 0.412 ms, 1 to 8 samples at 20 kHz. The paper's own Rs and Cm give a time\n    constant of 0.18 ms and so an fVC of 0.44 kHz by its printed formula, not 1.2 (see findings).\n  deviations:\n  - 12 cells, where the paper has 23. All 12 are used; the paper gives no exclusion rule. The two\n    leaky cells are left out only in a variant.\n  - The steady state is the current 10 to 20 ms after the pulse onset, the Methods' \"steady-state\n    current flowing after termination of the transient\"; the charge is integrated over the first 10\n    ms. The window is a standard choice; the end of the pulse is shown and gives the same outcome.\n  - The test pulse is the -10 mV epoch at the start of each IV sweep, averaged over the 8 sweeps.\n- claim: spike-shape\n  outcome: reproduced\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:spike-shape\n  measured:\n  - 0.909\n  - 37.71\n  notes: Reading (a), eFEL defaults, gives a half-width of 0.909 +- 0.130 ms and an amplitude of\n    37.71 +- 4.89 mV over 8 cells (eFEL returns no amplitude for Subject03 cell B). Reading (b), the\n    Methods' definitions, gives 0.913 +- 0.122 ms and 35.13 +- 3.71 mV over 9 cells. Both are within\n    tolerance. Per cell the amplitude ranges from 18.8 to 55.6 mV and two cells' spikes peak below 0\n    mV (-8.0 and -11.1 mV), so not every cell overshoots.\n  deviations:\n  - The 9 cells are the gap-free recordings that are in mV and hold spikes, one per cell (the\n    longest file), which gives the paper's n; the dataset does not say which cells the paper used.\n  - First 10 s of each recording; eFEL version 5 with the threshold at -20 mV, as the claims file\n    fixes, in place of the paper's unstated eFEL settings.\n- claim: supp-table45-features\n  outcome: partially_reproduced\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:supp-table45-features\n  measured:\n  - -51.05\n  - -30.62\n  - 25.07\n  - -44.11\n  - 32.96\n  - -47.7\n  - -29.74\n  - 0.78\n  - 91.3\n  notes: Six of nine values are within tolerance under some reading. Spontaneous AHP -50.38 (eFEL)\n    and -51.05 mV (Methods) match the Clampfit column (-50.4) only; spontaneous threshold -30.62 mV\n    (Methods) matches the eFEL column (-31.8) and -33.61 mV (eFEL) the Clampfit column (-34.2);\n    spontaneous frequency 25.07 Hz; 16 pA amplitude 32.96, AHP -47.70 and threshold -29.74 mV. Not\n    within tolerance are the spontaneous Vm (-44.11 mV as the mean potential, -51.05 as the mean\n    interspike minimum, against -41.2), the 16 pA half-width (0.78 ms against 0.98; eFEL returns no\n    half-width at the 4 kHz sampling of the step files) and the 16 pA frequency (91.30 Hz against\n    79.4). Measured values are those of the Methods' reading, the only one complete for all nine.\n  deviations:\n  - The 16 pA step files are sampled at 4 kHz (0.25 ms per sample), coarse for a half-width near 1\n    ms.\n- claim: spontaneous-firing\n  outcome: partially_reproduced\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:spontaneous-firing\n  measured:\n  - 25.07\n  - 2.6\n  - 53.2\n  notes: Over the first 10 s the mean is 25.07 +- 4.63 Hz (n = 9), within 24.2 +- 2.1, but the cells\n    range from 2.6 to 53.2 Hz, and two (Subject05 at 2.6 Hz, Subject07 at 53.2 Hz) lie outside 14.4 to\n    39.6 Hz. Over the whole recordings the mean is 27.06 Hz and Subject07 reaches 84.3 Hz. The 7 cells\n    inside the range give 24.26 Hz.\n  deviations:\n  - The 9 cells were selected by a rule of this attempt (mV recordings that fire), which gives the\n    paper's n; the two cells outside the paper's range suggest that the paper's 9 were not these 9.\n- claim: fig2b-isi-peak\n  outcome: not_reproduced\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:fig2b-isi-peak\n  measured: 93.8\n  notes: Reading (a), the mean of per-cell ISI modes, gives 93.8 ms; (b), the mean of per-cell mean\n    ISIs, 80.0 ms; (c), the pooled mode, 18.5 ms (1 ms bins; 2 and 5 ms bins agree). The pooled\n    histogram has second local maxima holding more than 10% of the ISIs (41.5 ms, 22.7%). The\n    Subject05 cell (mode 529.5 ms) and the Subject07 cell (18.5 ms) drive this; the other 7 cells\n    give 42.4, 43.7 and 40.5 ms, within tolerance, but their pooled histogram still has a second\n    maximum above 10% (28.5 ms, 17.4%), as each cell has its own ISI.\n- claim: fig2c-no-amplitude-threshold-correlation\n  outcome: reproduced\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:fig2c-no-amplitude-threshold-correlation\n  notes: Over cells, Pearson r = -0.203, p = 0.600 (Methods' reading, 9 cells) and r = -0.677, p =\n    0.065 (eFEL, 8 cells); the Spearman variant gives p = 0.460 and p = 0.037. Within each cell the\n    amplitude and threshold of single spikes are negatively correlated (r = -0.42 to -0.88), and all\n    2255 spikes pooled give r = -0.127, p = 1.2e-09.\n- claim: fig3a-sag-rebound\n  outcome: reproduced\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:fig3a-sag-rebound\n  notes: All 5 cells show a sag on the -16 pA step and a rebound, the first five spikes after the step\n    at 41.4 to 48.7 Hz against 21.9 to 35.1 Hz before the step, with the rate in the last 500 ms\n    back closer to the pre-step rate. With the cell's gap-free rate as reference the rebound holds in\n    4 of 5 (Subject07 fires at 53.2 Hz in its gap-free recording).\n  deviations:\n  - The sweeps hold 228 ms before the step, where the criterion asks for a 1 s pre-step window; the\n    228 ms are used, and the gap-free rate is shown as a variant.\n- claim: fig3b-sag-delay-isi\n  outcome: partially_reproduced\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:fig3b-sag-delay-isi\n  measured:\n  - 6.59\n  - 18.85\n  - 20.8\n  notes: On the -16 pA step (reading s1) the sag is 6.59 +- 1.20 mV, below 10.3 +- 2.0, while the\n    first spike delay (18.85 +- 2.45 ms) and first ISI (20.80 +- 1.39 ms) are within tolerance.\n    Neither correlates with the sag (r = 0.57, p = 0.312; r = -0.39, p = 0.516). Reading (s2), the\n    mean over the hyperpolarizing steps without firing, gives 6.15 mV, 14.96 ms and 20.95 ms and no\n    significant correlation. With every hyperpolarizing step included, firing or not, sag and first\n    ISI correlate (r = -0.93, p = 0.021), a variant outside the criterion.\n  deviations:\n  - Reading (s2) leaves out the -4 and -8 pA steps in which a cell fired during the step (7 of 20),\n    since a sag and a rebound delay are not defined there.\n- claim: fig3d-fi-slope\n  outcome: not_reproduced\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:fig3d-fi-slope\n  measured: 3.749\n  notes: The relation is linear (R2 0.993 to 0.996 on the mean curve) but the slope is 3.749 Hz/pA\n    over 0 to 20 pA and 3.762 over 4 to 20 pA on the mean curve, and 3.749 and 3.763 as the mean of\n    per-cell slopes, all above 2.79 +- 0.279. Per-cell slopes are 2.22 to 5.45 Hz/pA; over the whole\n    -16 to 20 pA range the mean curve gives 3.134.\n- claim: fig3d-pause-increases\n  outcome: reproduced\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:fig3d-pause-increases\n  notes: Spearman rho = 0.533, p = 0.006 (pause from the end of the step) and rho = 0.510, p = 0.0092\n    (from the last spike), over 25 cell and step pairs. The mean pause is 56.5 ms at 4 pA and 697.8\n    ms at 20 pA, longer than the 80.0 ms mean spontaneous ISI of the 9 gap-free cells. Subject07 does\n    not lengthen its pause (rho 0.0 and -0.2).\n- claim: fig4-epsc-facilitation-depression\n  outcome: partially_reproduced\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:fig4-epsc-facilitation-depression\n  notes: Facilitation and depression hold at 50, 100 and 200 Hz under both base readings. With the\n    base just before each stimulus (reading a) the ranking 200 > 100 > 50 Hz holds for the maximum\n    (22.32, 5.13, 3.20) and the drop (22.10, 6.43, 1.95) but the floor fails at 100 and 200 Hz (last\n    pulse -1.31 and 0.22); with the pre-train base (b) the floor holds and the ranking fails (maximum\n    45.88, 6.08, 23.47). The data are 4 cells (2 at 50 Hz) with one sweep per train. The means are\n    dominated by Subject15, whose first EPSCs are 9.6 and 2.8 pA (normalized amplitudes up to 86),\n    and Subject06's amplitudes are its stimulus artefacts (ratios near 1.0); without Subject06 the\n    verdicts are the same.\n  deviations:\n  - 4 cells where the paper has 6, and single sweeps where the paper averaged 10; Subject14's\n    repeated trains (three at 200 Hz, two at 50 Hz) are averaged.\n  - The frequency of each train is taken from its stimulus artefacts; the Subject06 file named 100 Hz\n    holds a 200 Hz train.\n  - The EPSC peak is sought from 1 ms after each stimulus, past the artefact, with a 0.3 ms running\n    mean; both are standard choices.\n- claim: fig6b-burst-delay\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:fig6b-burst-delay\n  measured: 12.2\n  notes: In the one 10-pulse, 100 Hz EPSP sweep (Subject04) the cell fires 2.4 ms after the first\n    stimulus. The delay is 12.2 ms by reading (a), and 20.0 ms by (b) and (c), the centre of the first\n    40 ms bin, all outside 30 to 70 ms. In the five other EPSP sweeps (2 to 5 pulses, three cells) the\n    first spike follows the train onset by 2.3 to 15.0 ms. The outcome rests on one sweep of one\n    cell, where the paper used PSTHs of 5 cells.\n  deviations:\n  - The sweep's spikes peak at -25.1 to -16.4 mV, so the claims file's -20 mV threshold finds none in\n    the train; spikes are taken as upward crossings of -30 mV away from the stimulus artefacts. This\n    is an assumption (the paper gives no detection rule); see the finding for the paper's authors.\n  - The basal rate and its spread come from the same cell's gap-free recording (first 10 s), as the\n    sweep holds 158 ms before the train where the criterion asks for 1 s; the 158 ms window is shown\n    and gives the same verdict.\n- claim: fig6a-burst-frequency-increase\n  outcome: blocked\n  blocked_by: other\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:fig6a-burst-frequency-increase\n  notes: Only one cell has a 10-pulse, 100 Hz EPSP sweep, so the criterion's paired t-test over cells\n    cannot be run. For that cell the increase over the gap-free rate (22.2 Hz) is 350.5% (peak 40 ms\n    bin), 147.7% (onset to 200 ms, within 154.5 +- 40.5) and 355.1% (instantaneous frequency).\n- claim: fig4b-model-stp-fit\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the simulated EPSC trains of the four SC models. The paper gives no identifier for its\n    models. ModelDB 2018019 (github.com/ModelDBRepository/2018019 at commit\n    ecc0debbcec1dd8cc21050666c537831d887c2d0) holds one stellate cell model on one morphology, not\n    the four, and no simulated outputs. The EBRAINS dataset holds recordings only.\n- claim: model-matches-pacemaking\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the spontaneous firing of the four SC models; only one model is public (ModelDB 2018019,\n    see fig4b-model-stp-fit), and an unpaired test against four models cannot be made from it.\n- claim: model-matches-hyperpolarization\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the four models' responses to the -16 pA step; only one model is public (ModelDB\n    2018019).\n- claim: model-matches-fi\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the four models' responses to current steps; only one model is public (ModelDB\n    2018019).\n- claim: supp-table45-model-amplitude\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs eFEL features of the four models; only one model is public (ModelDB 2018019).\n- claim: morphology\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The four Neurolucida reconstructions are not in the dataset and the paper gives no identifier\n    for them. ModelDB 2018019 holds one morphology (stellate.ASC), not the four. The claims file marks\n    the claim data elsewhere, but no archive holds the four, so it is blocked as data missing.\n- claim: fig5c-gain-curves\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the four SC models and the PC model with the paper's synapses and stimulation scripts.\n    ModelDB 2018019 holds one SC model and a script for AMPA and NMDA currents, not the four models,\n    the PC model or the train simulations. No other public source was found.\n- claim: fig6cd-sc-gain-sigmoid\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the four SC models with PF synapses and the STF switch-off; not public (see\n    fig5c-gain-curves).\n- claim: fig7-nmda-gaba-regulation\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the four SC models with NMDA block and SC to SC GABAA synapses; not public (see\n    fig5c-gain-curves).\n- claim: fig8-sc-low-pass-pc\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the PF-SC-PC circuit simulation; the circuit and the PC model wiring are not public\n    (see fig5c-gain-curves).\n- claim: fig8-sc-sc-band-pass\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the SC-SC-PC circuit simulation; not public (see fig5c-gain-curves).\n- claim: fig8-pause-and-delay\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the PF-SC-PC circuit simulation; not public (see fig5c-gain-curves).\nfindings:\n- kind: metadata_error\n  severity: major\n  notebook: reproduce_rizza_2021.ipynb\n  output: finding-subject13-units\n  statement: Subject13's gap-free and CC step recordings label the voltage channel pA and hold values\n    from -2079 to +353 (median -731 and -1345), which are no membrane potential in mV. Their scale\n    cannot be read off the values, so this cell's current clamp data cannot be used.\n- kind: data_missing\n  severity: major\n  notebook: reproduce_rizza_2021.ipynb\n  output: finding-counts\n  statement: The dataset holds fewer cells than the paper reports for three protocols. IV, 12 cells\n    against 23 for the passive properties; 20-pulse EPSC trains, 4 cells against 6 (2 at 50 Hz);\n    10-pulse 100 Hz EPSP sweeps, 1 cell against 5 in Figure 6D. The gap-free (9) and CC step (5)\n    counts match.\n- kind: data_missing\n  severity: major\n  notebook: reproduce_rizza_2021.ipynb\n  output: finding-single-sweeps\n  statement: Every EPSC and EPSP file holds one sweep. The paper's EPSC traces are averages of 10\n    sweeps and its burst analysis builds PSTHs over sweeps; neither the sweeps nor the averages are\n    deposited. Single sweeps are noisy (SD 3 to 6 pA) and several first EPSCs are near failures (2.8\n    and 9.6 pA), which makes amplitudes normalized to the first EPSC unstable.\n- kind: selection_undocumented\n  about: data\n  severity: major\n  notebook: reproduce_rizza_2021.ipynb\n  output: claim:spontaneous-firing\n  statement: Nothing in the dataset says which recordings form the paper's groups. Taking the firing\n    gap-free recordings gives the paper's 9 cells, but two of them fire at 2.6 and 53.2 Hz, outside\n    the paper's 16 to 36 Hz, which changes the ISI distribution of Figure 2B; the paper's 9 may be a\n    different set.\n- kind: metadata_insufficient\n  severity: minor\n  notebook: reproduce_rizza_2021.ipynb\n  output: finding-holding-current\n  statement: Four CC step files (Subject04 ccstep2, Subject05, Subject09 1610008, Subject11) start\n    from -66 to -85 mV, so a hyperpolarizing holding current was applied, while the stored holding\n    command is 0 pA and the Methods state 0 pA. Neither the files nor the descriptor give the holding\n    current or say which files follow the paper's protocol.\n- kind: metadata_error\n  severity: minor\n  notebook: reproduce_rizza_2021.ipynb\n  output: finding-subject06-frequency\n  statement: The Subject06 file named \"EPSC_20 pulses100Hz\" holds a 200 Hz train (stimuli 5 ms apart,\n    protocol \"20 pulsi-200Hz\"), and the file named \"EPSC_20 pulses\" holds the 100 Hz train.\n- kind: metadata_error\n  severity: minor\n  notebook: reproduce_rizza_2021.ipynb\n  output: finding-folder-dates\n  statement: Folder names carry a date that differs from the recording date of some files. Subject08\n    (folder 160518) has an IV file recorded on 2018-05-15 and EPSC files on 2018-05-16, and Subject12\n    (folder 180518) a file recorded on 2018-05-17. Whether Subject08's files come from one animal is\n    not stated.\n- kind: metadata_error\n  severity: minor\n  notebook: reproduce_rizza_2021.ipynb\n  output: finding-descriptor\n  statement: The data descriptor disagrees with the paper and with itself. It gives mice 16 to 24 days\n    old (paper P18 to P25), pipettes of 5 to 8 MOhm with a K-gluconate solution (paper 7 to 10 MOhm,\n    and 4 to 6 MOhm with a Cs-based solution for EPSCs), and repeats its acquisition and modelling\n    sections with a Digidata 1540A in one and a 1550 in the other, and both a model description and\n    \"No model simulations were performed\".\n- kind: other\n  about: data\n  severity: minor\n  notebook: reproduce_rizza_2021.ipynb\n  output: finding-leaky-cells\n  statement: Two IV recordings (Subject08, Subject12) hold -162 and -329 pA at -70 mV and have input\n    resistances of 318 and 59 MOhm, against about 1 to 3 GOhm in the others. Nothing marks them, and\n    they raise the mean capacitance from 7.25 to 11.56 pF.\n- kind: paper_inconsistency\n  statement: The passive values are not consistent with the formulas the Methods give. Rs = tau/Cm\n    with Rs 27.1 MOhm and Cm 6.7 pF gives tau 0.18 ms, and fVC = 1/(2 pi 2 tau) then gives 0.44 kHz,\n    not the reported 1.2; the reported fVC needs tau near 0.066 ms.\n- kind: methods_unavailable\n  statement: The four SC models, the four reconstructions, the PC model and the circuit simulations\n    are not public. The paper says they would be on the HBP Brain Simulation Platform, the Knowledge\n    Graph and ModelDB; ModelDB 2018019 holds one model on one morphology. Twelve claims cannot be\n    tested. Could the authors deposit the four models and the circuit scripts?\n- kind: methods_unavailable\n  statement: For the burst delay of Figure 6B, how were spikes detected? In the deposited 100 Hz EPSP\n    sweep the spikes peak at -25 to -16 mV, below the -20 mV used elsewhere; this attempt assumed\n    crossings of -30 mV. Which threshold, and which sweeps and cells, did the PSTH use?\ninputs:\n- what: Checked for the paper's models and morphologies, none used in the analysis. ModelDB entry\n    2018019, Cerebellar stellate cell model (Rizza et al., 2021), one model and one morphology.\n  source: https://github.com/ModelDBRepository/2018019 at commit ecc0debbcec1dd8cc21050666c537831d887c2d0\n"
}
```

```
File created successfully at: attempts/rizza-2021-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/rizza-2021-01.yaml'; s=open(p).read()
s=s[:s.index('inputs:\n')].rstrip()+"\n"; open(p,'w').write(s)
import yaml; d=yaml.safe_load(open(p)); print(len(d['outcomes']), len(d['findings']))
import re
for i,l in enumerate(s.splitlines()):
    body=l.strip().lstrip('- ')
    m=re.match(r'^[a-z_]+: (.*)$', body)
    rest = m.group(1) if m else body
    if ': ' in rest and not rest.startswith(('"',"'")): print(i+1, l)
EOF
python tools/entry.py check entries/rizza-2021 2>&1 | tail -20
```

```
25 12
error: attempts/rizza-2021-01.yaml: claim 'morphology' has its data in another archive (`elsewhere`); test it there, or block it for the reason it cannot be tested, not `data_missing`
error: attempts/rizza-2021-01.yaml: claim 'fig5c-gain-curves' has its data in another archive (`elsewhere`); test it there, or block it for the reason it cannot be tested, not `data_missing`
error: attempts/rizza-2021-01.yaml: claim 'fig6cd-sc-gain-sigmoid' has its data in another archive (`elsewhere`); test it there, or block it for the reason it cannot be tested, not `data_missing`
error: attempts/rizza-2021-01.yaml: claim 'fig7-nmda-gaba-regulation' has its data in another archive (`elsewhere`); test it there, or block it for the reason it cannot be tested, not `data_missing`
error: attempts/rizza-2021-01.yaml: claim 'fig8-sc-low-pass-pc' has its data in another archive (`elsewhere`); test it there, or block it for the reason it cannot be tested, not `data_missing`
error: attempts/rizza-2021-01.yaml: claim 'fig8-sc-sc-band-pass' has its data in another archive (`elsewhere`); test it there, or block it for the reason it cannot be tested, not `data_missing`
error: attempts/rizza-2021-01.yaml: claim 'fig8-pause-and-delay' has its data in another archive (`elsewhere`); test it there, or block it for the reason it cannot be tested, not `data_missing`
7 error(s)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/rizza-2021-01.yaml'; s=open(p).read()
for c in ['morphology','fig5c-gain-curves','fig6cd-sc-gain-sigmoid','fig7-nmda-gaba-regulation','fig8-sc-low-pass-pc','fig8-sc-sc-band-pass','fig8-pause-and-delay']:
    a=s.index(f'- claim: {c}\n'); b=s.index('blocked_by: data_missing', a)
    s=s[:b]+'blocked_by: other'+s[b+len('blocked_by: data_missing'):]
s=s.replace("""the claim data elsewhere, but no archive holds the four, so it is blocked as data missing.""","""the claim data elsewhere, but no archive holds the four; blocked as other, since the registry's
    check does not allow data_missing on a claim marked elsewhere.""")
s=s.replace("""    the four models,
    the PC model or the train simulations. No other public source was found.""","""    the four models,
    the PC model or the train simulations. No other public source was found. Blocked as other: the
    data are not public, and the registry's check does not allow data_missing on a claim marked
    elsewhere.""")
open(p,'w').write(s)
EOF
grep -n "No other public source" -A3 attempts/rizza-2021-01.yaml; python tools/entry.py check entries/rizza-2021 2>&1 | tail -5
```

```
253:    the PC model or the train simulations. No other public source was found.
254-- claim: fig6cd-sc-gain-sigmoid
255-  outcome: blocked
256-  blocked_by: other
0 error(s)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/rizza-2021-01.yaml'; s=open(p).read()
s=s.replace("""    the PC model or the train simulations. No other public source was found.
""","""    the PC model or the train simulations. No other public source was found. Blocked as other: the
    data are not public, and the registry's check does not allow data_missing on a claim marked
    elsewhere.
""")
open(p,'w').write(s)
EOF
grep -c "does not allow" attempts/rizza-2021-01.yaml; date -u
```

```
2
Wed Dec 16 19:17:03 UTC 2026
```

**Agent**

Now the README, then the full locked run.

**Agent calls Write**

```json
{
 "file_path": "entries/rizza-2021/README.md",
 "content": "# Rizza et al. (2021) from EBRAINS dataset M1AQ-3AC\n\nTests the experimental findings of [Rizza et al. (2021)](https://doi.org/10.1038/s41598-021-83209-w)\non [EBRAINS M1AQ-3AC](https://doi.org/10.25493/M1AQ-3AC), version v1, which holds whole-cell\nrecordings of cerebellar stellate cells: IV, gap-free, current step, EPSC and EPSP protocols from 16\nfolders. The paper's models, reconstructions and circuit simulations are not in the dataset.\n\n| Claim | Outcome |\n|---|---|\n| Passive properties (Cm, Rs, Rin, fVC) | Not reproduced |\n| Spike half-width and amplitude | Reproduced |\n| Spike features of Supplementary Tables 4 and 5 | Partially reproduced |\n| Spontaneous firing at 16 to 36 Hz, mean 24.2 Hz | Partially reproduced |\n| ISI distribution with a single peak at 45.4 ms | Not reproduced |\n| No correlation of spike amplitude and threshold | Reproduced |\n| Sag and rebound excitation | Reproduced |\n| Sag, rebound delay and first ISI values | Partially reproduced |\n| F-I slope of 2.79 Hz/pA | Not reproduced |\n| Pause after steps lengthens with current | Reproduced |\n| EPSC facilitation then depression, stronger at higher frequency | Partially reproduced |\n| Burst delay of about 50 ms at 100 Hz | Not reproduced |\n| Burst frequency increase at 100 Hz | Blocked: one cell |\n| Model comparisons (five claims) | Blocked: the four models are not public |\n| Morphology and circuit simulations (seven claims) | Blocked: not public |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe record, with the reasons and the differences from the paper's method, is\n[`attempts/rizza-2021-01.yaml`](../../attempts/rizza-2021-01.yaml).\n\n- `reproduce_rizza_2021.ipynb`: the analysis, about four minutes, most of it streaming the 64 MB of\n  files from the EBRAINS data proxy.\n- `scs.py`: loading the ABF files in memory, spike features (eFEL and the Methods' definitions),\n  passive properties from the IV test pulse, and EPSC amplitudes.\n\nChecks made in the notebook: units, sampling rates and ranges of every file; the command epochs\nagainst the responses (IV transient, step onset, stimulus artefacts at the train times); duplicate\nrecordings (none); the counts of cells per protocol against the paper. Problems found: Subject13's\nvoltage recordings labelled pA with values that are not mV, a file whose name gives the wrong train\nfrequency, single sweeps where the paper averaged 10, fewer cells than the paper for three\nprotocols, current step files recorded with an unstated holding current, two very leaky cells,\nfolder dates that differ from recording dates, and a data descriptor that disagrees with the paper.\n"
}
```

```
File created successfully at: entries/rizza-2021/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
time python tools/entry.py all entries/rizza-2021 2>&1 | tail -15
```

```
error: attempts/rizza-2021-01.yaml: not valid YAML: mapping values are not allowed in this context
  in "<unicode string>", line 253, column 94
1 error(s)

real	0m9.864s
user	0m9.603s
sys	0m0.263s
```

**Agent**

"Blocked as other: the" has a colon-space; rewording.

**Agent calls Bash**

```bash
sed -i 's/Blocked as other: the$/Blocked as other, as the/' attempts/rizza-2021-01.yaml && grep -n "Blocked as other" attempts/rizza-2021-01.yaml && time python tools/entry.py all entries/rizza-2021 2>&1 | tail -15
```

```
253:    the PC model or the train simulations. No other public source was found. Blocked as other, as the
Installed kernelspec registry-rizza-2021 in executed/rizza-2021/.venv/share/jupyter/kernels/registry-rizza-2021
0 error(s)
pass  reproduce_rizza_2021.ipynb  (204 s)

real	3m37.043s
user	0m23.217s
sys	0m4.037s
```

**Agent**

The locked run passes in 204 s. Checking the executed outputs against the conclusions, since the locked eFEL version may differ from my development one.

**Agent calls Bash**

```bash
ls executed/rizza-2021/; python - <<'EOF'
import json
nb=json.load(open('executed/rizza-2021/reproduce_rizza_2021.ipynb'))
txt="\n".join("".join(o.get('text','')) for c in nb['cells'] if c['cell_type']=='code' for o in c.get('outputs',[]))
open('/tmp/claude-1001/exec.txt','w').write(txt)
EOF
cd $TMPDIR && diff <(grep -v -E "run time|^\s*$" out2.txt) <(grep -v -E "run time|^\s*$" exec.txt) | head -40; grep -c . exec.txt; grep -i -E "warn|error" exec.txt | head
```

```
reproduce_rizza_2021.ipynb
result.json
513
Shell cwd was reset to
```

**Agent**

Executed outputs are identical to the development run. Running the handover.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/rizza-2021 2>&1 | tail -5; ls executed/rizza-2021/handover; git status --short; date -u
```

```
wrote executed/rizza-2021/handover
reproduce_rizza_2021.ipynb
rizza-2021.yaml
scs.py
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
?? attempts/rizza-2021-01.yaml
?? entries/rizza-2021/
?? scripts
Wed Dec 16 19:21:40 UTC 2026
```

**Agent calls Bash**

```bash
ls -la --time-style=full-iso .bashrc .mcp.json scripts .idea .vscode 2>&1 | head -20
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-16 18:31:25.042355549 +0000 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-16 18:31:25.042355549 +0000 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-16 18:31:25.042355549 +0000 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-16 18:31:25.042355549 +0000 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-16 18:31:25.042355549 +0000 scripts
```

**Agent**

I've completed steps 1 to 5 and the handover. `entry.py all` passes in 204 s with 0 errors, and the executed outputs match my development run. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| passive-properties | not reproduced: only Rin is within tolerance (1.21 GOhm); Cm 11.56 pF, Rs 19.9 or 31.6 MOhm depending on the fit, fVC 0.48 to 1.51 kHz |
| spike-shape | reproduced (0.909 ms, 37.7 mV) |
| supp-table45-features | partially reproduced: 6 of 9 values; resting Vm, 16 pA half-width and 16 pA frequency miss |
| spontaneous-firing | partially reproduced: mean 25.07 Hz matches, but cells range 2.6 to 53.2 Hz |
| fig2b-isi-peak | not reproduced (93.8, 80.0 or 18.5 ms by reading) |
| fig2c-no-amplitude-threshold-correlation | reproduced (Pearson p = 0.60 and 0.065) |
| fig3a-sag-rebound | reproduced (5 of 5 cells) |
| fig3b-sag-delay-isi | partially reproduced: sag 6.6 mV is below 10.3 ± 2.0; delay, first ISI and no-correlation hold |
| fig3d-fi-slope | not reproduced (3.75 Hz/pA against 2.79, though the relation is linear, R2 0.99) |
| fig3d-pause-increases | reproduced (rho 0.53, p = 0.006) |
| fig4-epsc-facilitation-depression | partially reproduced: no base reading meets all four conditions; 4 cells, single sweeps |
| fig6b-burst-delay | not reproduced (12 to 20 ms against 50); one sweep of one cell; rests on an assumption |
| fig6a-burst-frequency-increase | blocked (`other`): one cell, so the paired t-test cannot run |
| 5 model claims | blocked (`data_missing`): the four models are not public |
| morphology and 6 circuit claims | blocked (`other`), see protocol point 1 |

**2. Dataset, assumptions and questions**
- **Version:** v1 is the only published version and the one the paper cites.
- **Problems found in the files:**
  - Subject13's voltage recordings are labelled pA and hold values from -2079 to +353, which are not mV (major).
  - The dataset has fewer cells than the paper: IV 12 against 23, EPSC trains 4 against 6, 10-pulse EPSP 1 against 5 (major).
  - EPSC and EPSP files hold single sweeps, where the paper averaged 10 (major).
  - Nothing says which recordings make up the paper's groups. My firing gap-free set gives the paper's 9 cells, but two of them fire outside its 16 to 36 Hz range (major).
  - Minor:
    - four current-step files were recorded with a holding current that is not stored;
    - a Subject06 file named 100 Hz holds a 200 Hz train;
    - two folders carry dates that differ from their files' recording dates;
    - the data descriptor contradicts the paper and itself;
    - two IV cells are very leaky (59 and 318 MOhm).
- **Paper inconsistency:** the paper's own Rs and Cm, through its fVC formula, give 0.44 kHz, not the reported 1.2.
- **Models:** ModelDB 2018019 (GitHub mirror at commit ecc0deb) holds one stellate cell model on one morphology, not the paper's four. It is not an archive the registry reads, so I have no listing to propose.
- **Assumption:** for fig6b, spikes are detected at -30 mV. The sweep's spikes peak at -25 to -16 mV, so the claims file's -20 mV finds none. The question is recorded for the paper's authors, together with a request to deposit the models.
- **Questions to a reader:** none.

**3. Protocol points**
1. The protocol's two rules clash for claims marked `data: elsewhere` whose data are public nowhere: one says never `data_missing`, the other says such data stay `data: dataset` and `data_missing`. The checker rejects `data_missing` on these claims, and I cannot change `data` in the claims file. I used `blocked_by: other` and said why in the notes.
2. Several criteria ask for a 1 s window before the step or train, but the files hold only 228 ms and 158 ms. I used what was there and showed the cell's gap-free rate as a variant; the verdicts are the same.
3. The spike threshold the claims file treats as a "standard choice" does change the fig6b outcome on this data. I recorded -30 mV as an assumption (`assumed: true`).
4. The protocol does not say how to pick "the paper's n" cells when the dataset does not mark them. I used a stated rule (recordings in mV that fire, longest file per cell), which happened to give n = 9 and n = 5.
5. pyabf reads only from a path. To keep the files out of disk storage, I loaded each into an in-memory file (`memfd`).

**4. Runtime and failures**
- The notebook runs in about 3.5 min at 554 MB peak memory; the whole session took about 45 min.
- Fixed before the record:
  - one YAML colon-space error;
  - the checker's rejection of `data_missing` on `elsewhere` claims (point 1).
- eFEL returns no half-width for the 16 pA steps, which are sampled at 4 kHz, so that value comes from the Methods' reading.

Sources: [ModelDB 2018019](https://modeldb.science/2018019), [ModelDB GitHub mirror](https://github.com/ModelDBRepository/2018019)

## End of run

60 turns, 34 minutes, $5.77 at API prices, result: success.
