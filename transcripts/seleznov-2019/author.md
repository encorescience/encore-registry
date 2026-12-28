# seleznov-2019 · author · run 50689094196

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (74.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4a74a13-47e5-4b3c-a097-1a81245f9ceb/tool-results/bs98xkxea.txt

Preview (first 2KB):
Sun Dec 20 22:45:44 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4a74a13-47e5-4b3c-a097-1a81245f9ceb/tool-results/bs98xkxea.txt"
}
```

```
1	Sun Dec 20 22:45:44 UTC 2026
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
[... 1044 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025; cat claims/seleznov-2019.yaml; cat docs/archives/physionet.md; ls papers/datasets | grep selez; cat papers/datasets/seleznov-2019.yaml; ls targets | head; grep -rl eegmat targets | head
```

```
<persisted-output>
Output too large (45.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4a74a13-47e5-4b3c-a097-1a81245f9ceb/tool-results/b5v9071rk.txt

Preview (first 2KB):
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

paper:
10.3389-fnhum.2019.00270.txt
# Claims for Seleznov, Zyma, Kiyono, Tukaev, Popov, Chernykh & Shpenkov (2019), Front. Hum.
# Neurosci. 13:270, tested on PhysioNet eegmat.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-20, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access JATS from Europe PMC (PMC6694837), flattened to
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4a74a13-47e5-4b3c-a097-1a81245f9ceb/tool-results/b5v9071rk.txt"
}
```

```
1	entries/fouke-2025:
2	README.md
3	entry.yaml
4	omr.py
5	reproduce_fouke_2025.ipynb
6	requirements.in
7	requirements.lock.txt
8	
9	paper:
10	10.3389-fnhum.2019.00270.txt
11	# Claims for Seleznov, Zyma, Kiyono, Tukaev, Popov, Chernykh & Shpenkov (2019), Front. Hum.
12	# Neurosci. 13:270, tested on PhysioNet eegmat.
13	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
14	# 2026-12-20, protocol pilot-20 as stated in docs/protocol.md.
15	#
16	# Text read: the version of record, open access JATS from Europe PMC (PMC6694837), flattened to
17	# paper/10.3389-fnhum.2019.00270.txt: main text, Methods and figure legends. The paper has no
18	# supplement. It links no code; it says only that the analysis was written in Python 3.6 and the
19	# tests run with SciPy (Methods, EEG Recordings and Preprocessing; Statistical Analysis). The
20	# PDF was not needed. The data are described in more detail in Zyma et al. (2019), cited by the
[... 690 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*.txt; cat paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; awk '/## Materials and Methods|## Methods/{f=1} /## Discussion/{f=0} f' *.txt | head -c 30000
```

```
## Materials and Methods

## Data Collection

The detailed description of the data used in the present study, experiment design, participants can be found in Zyma et al. ( 2019 ). Here, we briefly outline the main points.

## Participants

In total, 66 healthy right-handed volunteers (47 women and 19 men), 1st–3rd year students of the Taras Shevchenko National University of Kyiv (Educational and Scientific Centre “Institute of Biology and Medicine” and Faculty of Psychology) aged 18–26 years (M age = 18.6, SD = 0.87 years) participated in this study. The participants were eligible to enroll in the study if they had normal or corrected-to-normal visual acuity, normal color vision, had no clinical manifestations of mental or cognitive impairment, verbal or non-verbal learning disabilities. Exclusion criteria were: the use of psychoactive medication, drug or alcohol addiction and psychiatric or neurological complaints.

The study was approved by the Bioethics Commission of Educational and Scientific Centre “Institute of Biology and Medicine,” Taras Shevchenko National University of Kyiv and written informed consent was obtained from each subject in accordance with the World Medical Association (WMA) Declaration of Helsinki—ethical principles for the medical research involving human subjects (Helsinki, Finland, June 1964), the Declaration of Principles on Tolerance (28th session of the General Conference of UNESCO, Paris, November 16, 1995), the Convention for the protection of Human Rights and Dignity of the Human Being with regard to the Application of Biology and Medicine: Convention on Human Rights and Biomedicine (Oviedo, April 04, 1997).

## EEG Recordings and Preprocessing

The EEGs were recorded monopolarly using Neurocom EEG 23-channel system (XAI-MEDICA, Ukraine). The electrodes (silver/silver chloride) were placed on the scalp at symmetrical anterior frontal (Fp1, Fp2), frontal (F3, F4, Fz, F7, F8), central (C3, C4, Cz) parietal (P3, P4, Pz), occipital (O1, O
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd ..; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 3000 entries/fouke-2025/README.md; echo; cat attempts/fouke-2025-01.yaml | head -150
```

```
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
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,400p attempts/fouke-2025-01.yaml | grep -v "^    " | head -80; python3 -c "
import json;d=json.load(open('targets/physionet.json'));
t=[x for x in (d if isinstance(d,list) else d.get('targets',d.get('datasets',[]))) if 'eegmat' in json.dumps(x)[:300]]
x=t[0]; print({k:(v if k!='files' else len(v)) for k,v in x.items()}); print(x['files'][:5] if 'files' in x else '')
"
```

```
outcome: not_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1h-zf-higher-angular-acceleration
  notes: With angular acceleration as the Methods define it, DC are higher than ZF for all nine
  deviations:
  - Follows the Methods' definition (degrees per second squared) on heading resampled to 30 Hz;
  - Heading is taken from the cumulative sum of `f0_vtheta`, as the code does; in DC files it does
- claim: figs1e-dc-respond-less-monocular
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:figs1e-dc-respond-less-monocular
  notes: Species effect F = 23.3, p = 2.5e-06. DC turn less toward the stimulus than ZF for
  deviations:
  - Codes 9 and 11 are assigned as the figure code has them; the stimulus software's conversion
- claim: fig1c-continuous-vs-bouts
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1c-continuous-vs-bouts
  notes: The median-to-mean ratio of instantaneous speed is 0.306 in ZF (25 fish, 0.244 to 0.580)
  deviations:
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -c "
import json;d=json.load(open('$OLDPWD/targets/physionet.json'));
x=[x for x in d if x['id']=='eegmat'][0]
for f in x['files']:
  if not f['path'].endswith('.edf'): print(f)
"; curl -sL https://physionet.org/files/eegmat/1.0.0/README.txt; curl -sL https://physionet.org/files/eegmat/1.0.0/subject-info.csv | head -50; curl -sL https://physionet.org/files/eegmat/1.0.0/RECORDS | head -5; python3 -c "import mne, wfdb, pyedflib" ; which uv
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python tools/entry.py --help 2>&1 | head -30; grep -n "python_version\|PYTHON\b\|REGISTRY_PYTHON\|3\.1[0-9]" tools/entry.py | head -20; ls ~/.cache 2>/dev/null
```

```
Exit code 2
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
[... 12 more lines not kept]
```

**Agent**

Let me create the entry skeleton and lock to get an environment.

**Agent calls Bash**

```bash
mkdir -p entries/seleznov-2019 && cd entries/seleznov-2019 && printf "fsspec\naiohttp\nrequests\nmatplotlib\nnumpy\npandas\npyedflib\nscipy\n" > requirements.in && cat > entry.yaml <<'EOF'
schema_version: 1
name: seleznov-2019
type: reproduction
title: DFA, coherence and spectral power of EEG during mental arithmetic (Seleznov et al. 2019)
description: Tests the findings of Seleznov, Zyma, Kiyono, Tukaev, Popov, Chernykh and Shpenkov
  (2019) on PhysioNet eegmat 1.0.0, which holds the resting and mental arithmetic EEG of the 36
  subjects with their count quality and number of subtractions. It compares theta and beta power,
  DFA exponents of band power series and coherence between rest and count within the good (G) and
  bad (B) counters.
license: Apache-2.0
notebooks:
- path: reproduce_seleznov_2019.ipynb
  title: Reproducing Seleznov et al. (2019) from PhysioNet eegmat 1.0.0
  runtime_minutes: 10
helpers:
- eegmat.py
related:
- id: physionet:eegmat/1.0.0
  relation: uses_data
- id: doi:10.3389/fnhum.2019.00270
  relation: reproduces
EOF
cd ../..; python tools/entry.py lock entries/seleznov-2019 2>&1 | tail -5; ls entries/seleznov-2019; cat entries/seleznov-2019/entry.yaml | grep python
```

```
wrote seleznov-2019/requirements.lock.txt (Python 3.13, with hashes)
entry.yaml
requirements.in
requirements.lock.txt
python: "3.13"
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q -p 3.13 venv && . venv/bin/activate && uv pip install -q -r entries/seleznov-2019/requirements.lock.txt ipykernel nbformat nbclient 2>&1 | tail -3; python -c "import pyedflib, fsspec; print(pyedflib.__version__)"
```

```
0.1.42
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > survey.py <<'EOF'
import fsspec, numpy as np, hashlib
def read_edf(b):
    h=b[:256]; ns=int(h[252:256]); nrec=int(h[236:244]); dur=float(h[244:252])
    o=256
    def f(w): 
        nonlocal o
        r=[b[o+i*w:o+(i+1)*w].decode().strip() for i in range(ns)]; o+=ns*w; return r
    lab=f(16); tr=f(80); dim=f(8); pmin=f(8);pmax=f(8);dmin=f(8);dmax=f(8);pf=f(80);nsr=list(map(int,f(8)));f(32)
    return dict(start=h[168:184].decode(),ns=ns,nrec=nrec,dur=dur,lab=lab,dim=dim,pmin=pmin,pmax=pmax,dmin=dmin,dmax=dmax,pf=pf,nsr=nsr,hdr=int(h[184:192]),tr=tr)
for name in ["Subject00_1.edf","Subject00_2.edf"]:
    with fsspec.open("https://physionet.org/files/eegmat/1.0.0/"+name, block_size=2**20) as fh: b=fh.read()
    print(name,len(b),hashlib.sha256(b).hexdigest()[:12]); print(read_edf(b))
EOF
python survey.py
```

```
Subject00_1.edf 3848636 8b23c443f2f5
{'start': '01.01.1100.00.00', 'ns': 22, 'nrec': 182, 'dur': 1.0, 'lab': ['EEG Fp1', 'EEG Fp2', 'EEG F3', 'EEG F4', 'EEG F7', 'EEG F8', 'EEG T3', 'EEG T4', 'EEG C3', 'EEG C4', 'EEG T5', 'EEG T6', 'EEG P3', 'EEG P4', 'EEG O1', 'EEG O2', 'EEG Fz', 'EEG Cz', 'EEG Pz', 'EEG A2-A1', 'ECG ECG', 'EDF Annotations'], 'dim': ['uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'uV', 'mV', ''], 'pmin': ['-45.1698', '-69.2185', '-73.6162', '-50.1026', '-56.3404', '-57.2507', '-61.1141', '-45.2072', '-50.0255', '-45.4491', '-61.9776', '-48.2759', '-51.5118', '-53.3472', '-63.3151', '-77.3661', '-47.3684', '-55.444', '-52.0045', '-13.563', '-0.20503', '-1'], 'pmax': ['59.35658', '50.76077', '93.88263', '77.01876', '64.64923', '67.24512', '50.32423', '64.2904', '67.81637', '69.80638', '66.61556', '64.43823', '56.91655', '59.32703', '79.9504', '86.36356', '78.01157', '50.49181', '52.18153', '22.46692', '0.654943', '1'], 'dmin': ['-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768', '-32768'], 'dmax': ['32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767', '32767'], 'pf': ['HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz', 'HP:0.500000Hz LP:4
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python -c "
import pandas as pd
d=pd.read_csv('https://physionet.org/files/eegmat/1.0.0/subject-info.csv'); print(d.dtypes); print(d.groupby('Count quality')['Number of subtractions'].agg(['count','mean','std',lambda s:s.std(ddof=0)]))
s=d.sort_values('Number of subtractions'); print(s[['Subject','Number of subtractions','Count quality']].head(14).to_string())
print(s.head(12)['Number of subtractions'].agg(['mean','std']), s.tail(24)['Number of subtractions'].agg(['mean','std']))
"
```

```
Subject                       str
Age                         int64
Gender                        str
Recording year              int64
Number of subtractions    float64
Count quality               int64
dtype: object
               count       mean       std  <lambda_0>
Count quality                                        
0                 10   6.218000  3.369170    3.196275
1                 26  21.994615  7.456117    7.311324
      Subject  Number of subtractions  Count quality
10  Subject10                    1.00              0
21  Subject21                    1.00              0
6   Subject06                    4.35              0
22  Subject22                    4.47              0
9   Subject09                    7.00              0
19  Subject19                    7.06              0
4   Subject04                    8.60              0
14  Subject14                    9.00              0
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Sun Dec 20 22:47:37 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "entries/seleznov-2019/eegmat.py",
 "content": "\"\"\"Loading PhysioNet eegmat 1.0.0 and the measures of Seleznov et al. (2019).\n\nDataset: physionet:eegmat/1.0.0 (doi:10.13026/c2jq1p), read from\nhttps://physionet.org/files/eegmat/1.0.0/<path>, each file checked against the SHA-256 that the\nversion's SHA256SUMS.txt gives.\n\nWhere each parameter comes from:\n\n- Channels, 19 sites of the 10-20 scheme: paper, Methods, EEG Recordings and Preprocessing.\n- Last minute of rest, first minute of count: paper, Methods, Experiment Design (\"we analyzed EEG\n  during the last minute of rest state and the first minute of the mental arithmetic\").\n- Bands theta1 4.1-5.8, theta2 5.9-7.4, beta1 13-19.9, beta2 20-25 Hz: paper, Methods, EEG\n  Frequency Ranges. A bin is in a band when its frequency is within the closed interval (a\n  standard choice; at the 0.1 Hz resolution of 10 s segments the bounds fall on bins, at the\n  1.95 Hz of 256 samples no bin lies in either theta band whichever way the bounds are taken).\n- Welch PSD: paper, Methods, Power Spectral Density Maps. Segment length is open (claims file\n  header): readings 256 samples with a Hann window (scipy default) and 10 s Hamming segments.\n  Band power is the sum of the bins in the band (claims file header: sum or mean cannot change a\n  test).\n- Spectrogram for DFA, 10 s Hamming windows advanced by 0.1 s: paper, Methods, Detrended\n  Fluctuation Analysis, with the reading of \"0.1 s overlap\" the claims file header takes.\n- DFA of order k on the band power series, crossover by AIC, alpha the slope above the\n  crossover: paper, Methods, Detrended Fluctuation Analysis. Window sizes and the crossover fit\n  are open; the claims file header fixes window sizes log-spaced from 4 samples to a quarter of\n  the series (half as a variant) and the fit as a continuous two-segment line against one line,\n  AIC from the residual sum of squares. Fixed here (standard choices): 20 log-spaced sizes,\n  rounded to integers and made unique; at least 3 sizes on each side of a candidate crossover;\n  AIC = m ln(RSS/m) + 2p with p = 2 for one line and p = 4 for the broken line (two slopes, an\n  intercept and the crossover).\n- Coherence, magnitude-squared (Bendat and Piersol), Welch-averaged cross-spectra, mean over the\n  band's bins: paper, Methods, Coherence. Segment length open, as for the PSD. Surrogates: the\n  Fourier phases of one signal of the pair shifted by a uniform random number in -pi..pi, 100\n  times: paper, Methods, Coherence. Fixed here: the second signal of each pair (j in i < j) is\n  the one randomized, and one set of 100 surrogates is drawn per channel and used for every pair\n  it is the second signal of (the paper draws per pair; the surrogate coherence of independent\n  signals has the same distribution either way). Validity: the claims file header's one-sample\n  t-test of the 100 surrogate coherences against the observed one, observed higher, p < 0.05.\n\"\"\"\nimport hashlib\nimport io\nimport zlib\n\nimport fsspec\nimport numpy as np\nimport pandas as pd\nfrom scipy import signal, stats\n\nVERSION = \"1.0.0\"\nBASE = f\"https://physionet.org/files/eegmat/{VERSION}/\"\nFS = 500\nCHANNELS = [\"Fp1\", \"Fp2\", \"F3\", \"F4\", \"Fz\", \"F7\", \"F8\", \"C3\", \"C4\", \"Cz\",\n            \"P3\", \"P4\", \"Pz\", \"O1\", \"O2\", \"T3\", \"T4\", \"T5\", \"T6\"]\nBANDS = {\"theta1\": (4.1, 5.8), \"theta2\": (5.9, 7.4), \"beta1\": (13.0, 19.9), \"beta2\": (20.0, 25.0)}\nSTATES = (\"rest\", \"count\")\nPAIRS = [(i, j) for i in range(19) for j in range(i + 1, 19)]\n\n\ndef fetch(path, sha256=None):\n    \"\"\"Read one file of the pinned version whole into memory, checking its SHA-256.\"\"\"\n    with fsspec.open(BASE + path, \"rb\", block_size=2**20) as fh:\n        data = fh.read()\n    digest = hashlib.sha256(data).hexdigest()\n    if sha256 is not None and digest != sha256:\n        raise ValueError(f\"{path}: SHA-256 {digest} differs from the list ({sha256})\")\n    return data, digest\n\n\ndef checksums():\n    \"\"\"The version's SHA256SUMS.txt as a dict path -> sha256.\"\"\"\n    data, _ = fetch(\"SHA256SUMS.txt\")\n    out = {}\n    for line in data.decode().splitlines():\n        if line.strip():\n            h, p = line.split(maxsplit=1)\n            out[p.strip()] = h\n    return out\n\n\ndef parse_edf(data):\n    \"\"\"Parse EDF bytes: header fields and physical signals (dict label -> float array).\"\"\"\n    h = data[:256]\n    ns = int(h[252:256])\n    nrec = int(h[236:244])\n    off = 256\n\n    def field(width):\n        nonlocal off\n        vals = [data[off + i * width: off + (i + 1) * width].decode(\"ascii\").strip() for i in range(ns)]\n        off += ns * width\n        return vals\n\n    labels = field(16); field(80); units = field(8)\n    pmin = np.array(field(8), float); pmax = np.array(field(8), float)\n    dmin = np.array(field(8), float); dmax = np.array(field(8), float)\n    prefilter = field(80); nsamp = np.array(field(8), int); field(32)\n    header = dict(start=h[168:184].decode(), n_records=nrec, record_s=float(h[244:252]),\n                  labels=labels, units=units, prefilter=prefilter, samples_per_record=nsamp,\n                  header_bytes=int(h[184:192]))\n    rec = np.frombuffer(data[off: off + nrec * nsamp.sum() * 2], dtype=\"<i2\").reshape(nrec, nsamp.sum())\n    edges = np.concatenate([[0], np.cumsum(nsamp)])\n    sigs = {}\n    for k, lab in enumerate(labels):\n        raw = rec[:, edges[k]:edges[k + 1]]\n        if lab == \"EDF Annotations\":\n            header[\"annotations\"] = b\"\".join(raw.astype(\"<i2\").tobytes() for raw in raw)\n            continue\n        gain = (pmax[k] - pmin[k]) / (dmax[k] - dmin[k])\n        sigs[lab] = (raw.reshape(-1).astype(float) - dmin[k]) * gain + pmin[k]\n    return header, sigs\n\n\ndef subject_info():\n    data, digest = fetch(\"subject-info.csv\")\n    return pd.read_csv(io.BytesIO(data)), digest\n\n\ndef load_record(subject, state, sums):\n    \"\"\"The 19 EEG channels (19 x 30000, microvolts) of the analysed minute of one record.\n\n    Rest: last 60 s of the _1 file; count: first 60 s of the _2 file (Methods, Experiment Design).\n    \"\"\"\n    path = f\"{subject}_{1 if state == 'rest' else 2}.edf\"\n    data, digest = fetch(path, sums[path])\n    header, sigs = parse_edf(data)\n    x = np.vstack([sigs[\"EEG \" + c] for c in CHANNELS])\n    n = 60 * FS\n    seg = x[:, -n:] if state == \"rest\" else x[:, :n]\n    return seg, header, digest, x.shape[1]\n\n\ndef band_mask(f, band):\n    lo, hi = BANDS[band]\n    return (f >= lo - 1e-9) & (f <= hi + 1e-9)\n\n\nWELCH = {\"a_256_hann\": dict(window=\"hann\", nperseg=256),\n         \"b_10s_hamming\": dict(window=\"hamming\", nperseg=10 * FS)}\n\n\ndef band_power(x, reading):\n    \"\"\"Welch band power (sum of bins), array channels x bands; NaN where a band has no bin.\"\"\"\n    f, p = signal.welch(x, fs=FS, **WELCH[reading], axis=-1)\n    out = np.full((x.shape[0], len(BANDS)), np.nan)\n    for b, band in enumerate(BANDS):\n        m = band_mask(f, band)\n        if m.any():\n            out[:, b] = p[:, m].sum(axis=1)\n    return out\n\n\ndef band_power_series(x):\n    \"\"\"Spectrogram (10 s Hamming, step 0.1 s) band power series, array channels x bands x frames.\"\"\"\n    f, t, s = signal.spectrogram(x, fs=FS, window=\"hamming\", nperseg=10 * FS,\n                                 noverlap=10 * FS - FS // 10, axis=-1, mode=\"psd\")\n    return np.stack([s[:, band_mask(f, band), :].sum(axis=1) for band in BANDS], axis=1)\n\n\ndef scales(n_points, top=4):\n    \"\"\"Window sizes, log-spaced from 4 to n_points // top.\"\"\"\n    return np.unique(np.round(np.logspace(np.log10(4), np.log10(n_points // top), 20)).astype(int))\n\n\ndef dfa_fluct(y, ns, order):\n    \"\"\"F(n) of DFA of the given order (polynomial degree of the detrending fit).\"\"\"\n    prof = np.cumsum(y - y.mean())\n    out = []\n    for n in ns:\n        m = len(prof) // n\n        segs = prof[: m * n].reshape(m, n)\n        t = np.arange(n)\n        v = np.vander(t, order + 1)\n        coef, *_ = np.linalg.lstsq(v, segs.T, rcond=None)\n        res = segs.T - v @ coef\n        out.append(np.sqrt(np.mean(res ** 2)))\n    return np.array(out)\n\n\ndef crossover(lx, ly, min_side=3):\n    \"\"\"Index of the crossover by AIC (one line against a continuous broken line), or 0.\"\"\"\n    m = len(lx)\n    a1 = np.polyfit(lx, ly, 1)\n    rss1 = np.sum((ly - np.polyval(a1, lx)) ** 2)\n    aic1 = m * np.log(rss1 / m) + 2 * 2\n    best, best_aic = 0, aic1\n    for k in range(min_side - 1, m - min_side):\n        xk = lx[k]\n        design = np.column_stack([np.ones(m), lx, np.maximum(0, lx - xk)])\n        coef, *_ = np.linalg.lstsq(design, ly, rcond=None)\n        rss = np.sum((ly - design @ coef) ** 2)\n        aic = m * np.log(rss / m) + 2 * 4\n        if aic < best_aic:\n            best, best_aic = k, aic\n    return best\n\n\ndef dfa_alpha(y, order=2, top=4, cross_from=None):\n    \"\"\"Long-range DFA exponent: slope of log F(n) on log n above the AIC crossover.\n\n    cross_from, a tuple (ns, index), imposes another series' crossover (used for DFA1 and DFA3\n    with the DFA2 crossover, claim dfa-orders-converge). Returns (alpha, crossover window size).\n    \"\"\"\n    ns = scales(len(y), top)\n    lx = np.log10(ns)\n    ly = np.log10(dfa_fluct(y, ns, order))\n    k = crossover(lx, ly) if cross_from is None else cross_from\n    return np.polyfit(lx[k:], ly[k:], 1)[0], ns[k], k\n\n\ndef phase_surrogates(x, n_sur, rng):\n    \"\"\"Phase-randomized surrogates (n_sur x len) of one signal (Methods, Coherence).\"\"\"\n    fx = np.fft.rfft(x)\n    ph = rng.uniform(-np.pi, np.pi, size=(n_sur, fx.size))\n    ph[:, 0] = 0\n    if x.size % 2 == 0:\n        ph[:, -1] = 0\n    return np.fft.irfft(fx[None, :] * np.exp(1j * ph), n=x.size, axis=-1)\n\n\ndef _segment_ffts(x, nperseg, window):\n    \"\"\"Windowed, detrended (constant) segment FFTs with 50% overlap, as scipy.signal.csd does.\"\"\"\n    step = nperseg - nperseg // 2\n    nseg = (x.shape[-1] - nperseg) // step + 1\n    idx = np.arange(nperseg)[None, :] + step * np.arange(nseg)[:, None]\n    seg = x[..., idx]\n    seg = seg - seg.mean(axis=-1, keepdims=True)\n    w = signal.get_window(window, nperseg)\n    return np.fft.rfft(seg * w, axis=-1), np.fft.rfftfreq(nperseg, 1 / FS)\n\n\ndef coherence_with_surrogates(x, reading, rng, n_sur=100):\n    \"\"\"Band coherence of all 171 pairs, the 100 surrogate coherences, and validity.\n\n    Returns coh (pairs x bands), sur (pairs x bands x n_sur), valid (pairs x bands, bool), with\n    NaN for bands with no bin at this segment length. The coherence equals\n    scipy.signal.coherence with the same window and segment length.\n    \"\"\"\n    par = WELCH[reading]\n    X, f = _segment_ffts(x, par[\"nperseg\"], par[\"window\"])  # ch x seg x freq\n    masks = [band_mask(f, b) for b in BANDS]\n    keep = np.any(masks, axis=0)\n    X = X[..., keep]\n    fk = f[keep]\n    bm = [band_mask(fk, b) for b in BANDS]\n    pxx = np.mean(np.abs(X) ** 2, axis=1)  # ch x freq\n    nb = len(BANDS)\n    coh = np.full((len(PAIRS), nb), np.nan)\n    sur = np.full((len(PAIRS), nb, n_sur), np.nan)\n    sur_spec = []\n    for j in range(x.shape[0]):\n        s = phase_surrogates(x[j], n_sur, rng)\n        S, _ = _segment_ffts(s, par[\"nperseg\"], par[\"window\"])\n        sur_spec.append(S[..., keep])  # n_sur x seg x freq\n    for p, (i, j) in enumerate(PAIRS):\n        cxy = np.abs(np.mean(X[i] * np.conj(X[j]), axis=0)) ** 2 / (pxx[i] * pxx[j])\n        S = sur_spec[j]\n        pss = np.mean(np.abs(S) ** 2, axis=1)\n        cs = np.abs(np.mean(X[i][None] * np.conj(S), axis=1)) ** 2 / (pxx[i][None] * pss)\n        for b in range(nb):\n            if bm[b].any():\n                coh[p, b] = cxy[bm[b]].mean()\n                sur[p, b] = cs[:, bm[b]].mean(axis=1)\n    t, pv = stats.ttest_1samp(sur, coh[..., None], axis=-1, alternative=\"less\")\n    valid = (pv < 0.05) & np.isfinite(coh)\n    return coh, sur, valid\n\n\ndef seed(paper_claim):\n    return zlib.crc32(paper_claim.encode())\n"
}
```

```
File created successfully at: entries/seleznov-2019/eegmat.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/seleznov-2019 && python - <<'EOF'
import re
s=open('eegmat.py').read()
s=s.replace('header["annotations"] = b"".join(raw.astype("<i2").tobytes() for raw in raw)','header["annotations"] = raw.astype("<i2").tobytes()')
open('eegmat.py','w').write(s)
EOF
cd $TMPDIR && . venv/bin/activate && cat > t1.py <<'EOF'
import sys,time,resource; sys.path.insert(0,'entries/seleznov-2019')
import eegmat as E, numpy as np
from scipy import signal
t=time.time(); sums=E.checksums(); print(len(sums), time.time()-t)
x,h,d,n=E.load_record("Subject00","rest",sums); print(x.shape,n,time.time()-t); print(h['annotations'][:200])
for r in E.WELCH: print(r, E.band_power(x,r)[:3])
t=time.time(); bp=E.band_power_series(x); print(bp.shape, time.time()-t)
t=time.time()
for c in range(19):
  for b in range(4):
    a=E.dfa_alpha(bp[c,b]); 
print('dfa',time.time()-t, a, E.scales(501))
for c in [0,5,10]: print([np.round(E.dfa_alpha(bp[c,b])[:2],3) for b in range(4)])
rng=np.random.default_rng(1)
for r in E.WELCH:
  t=time.time(); coh,sur,val=E.coherence_with_surrogates(x,r,rng); print(r,time.time()-t, np.nanmean(coh,0), np.nanmean(sur,(0,2)), val.mean(0))
  f,c=signal.coherence(x[0],x[1],fs=500,**E.WELCH[r]); print([c[E.band_mask(f,b)].mean() if E.band_mask(f,b).any() else None for b in E.BANDS], coh[0])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
python t1.py
```

```
/tmp/claude-1001/t1.py:16: RuntimeWarning: Mean of empty slice
  t=time.time(); coh,sur,val=E.coherence_with_surrogates(x,r,rng); print(r,time.time()-t, np.nanmean(coh,0), np.nanmean(sur,(0,2)), val.mean(0))
75 0.8201053142547607
(19, 30000) 91000 2.1634714603424072
b'+0\x14\x14\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00+1\x14\x14\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
a_256_hann [[       nan        nan 4.37515185 1.85618661]
 [       nan        nan 5.65614439 2.31244134]
 [       nan        nan 7.29319348 3.24356962]]
b_10s_hamming [[39.42686592 32.2685737  58.81804722 48.96821935]
 [49.71994812 40.73264529 76.92080406 61.88019449]
 [72.61291998 52.34430733 99.3656921  84.45614351]]
(19, 4, 501) 0.7527916431427002
dfa 0.15223908424377441 (np.float64(1.7775597903844214), np.int64(42), 13) [  4   5   6   7   8  10  12  14  17  20  24  29  35  42  51  61  73  87
 104 125]
[array([ 1.578, 61.   ]), array([ 1.516, 73.   ]), array([ 1.9, 42. ]), array([ 2.363, 29.   ])]
[array([ 1.662, 61.   ]), array([ 0.951, 73.   ]), array([ 2.492, 24.   ]), array([ 2.255, 29.   ])]
[array([ 2.142, 51.   ]), array([ 1.92, 61.  ]), array([ 1.986, 42.   ]), array([ 1.385, 61.   ])]
a_256_hann 2.9723973274230957 [       nan        nan 0.32839822 0.31583175] [       nan        nan 0.00628463 0.00607656] [0.        
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > t2.py <<'EOF'
import sys,time; sys.path.insert(0,'entries/seleznov-2019')
import eegmat as E, numpy as np
sums=E.checksums()
for s in ["Subject01","Subject05"]:
  for st in E.STATES:
    x,*_=E.load_record(s,st,sums); bp=E.band_power_series(x)
    for top in (4,2):
      a=np.array([[E.dfa_alpha(bp[c,b],top=top)[0] for b in range(4)] for c in range(19)])
      cr=np.array([[E.dfa_alpha(bp[c,b],top=top)[1] for b in range(4)] for c in range(19)])
      print(s,st,top,np.round(np.median(a,0),2), np.median(cr,0))
EOF
python t2.py
```

```
Subject01 rest 4 [2.27 2.07 2.13 2.17] [42. 42. 42. 29.]
Subject01 rest 2 [1.38 1.57 1.43 1.57] [84. 54. 68. 54.]
Subject01 count 4 [2.05 2.22 2.   2.4 ] [42. 35. 42. 35.]
Subject01 count 2 [1.48 1.82 1.56 1.03] [ 68.  44.  54. 105.]
Subject05 rest 4 [1.58 1.64 2.28 1.87] [61. 61. 35. 51.]
Subject05 rest 2 [1.75 1.16 1.68 1.38] [54. 84. 68. 68.]
Subject05 count 4 [2.   1.67 1.64 1.87] [51. 73. 61. 51.]
Subject05 count 2 [1.45 1.4  1.59 1.45] [68. 84. 54. 68.]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python -c "
import sys; sys.path.insert(0,'entries/seleznov-2019')
import eegmat as E, numpy as np
rng=np.random.default_rng(0); x=rng.standard_normal((19,30000)); bp=E.band_power_series(x)
for top in (4,2): print(top, np.round(np.median([[E.dfa_alpha(bp[c,b],top=top)[0] for b in range(4)] for c in range(19)],0),2))
y=rng.standard_normal(501); print('white series', E.dfa_alpha(y)[:2])
"; date -u
```

```
4 [2.07 1.78 1.91 2.03]
2 [1.44 1.4  1.49 1.59]
white series (np.float64(0.5258176693908521), np.int64(6))
Sun Dec 20 22:49:39 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/seleznov-2019 && cat >> eegmat.py <<'EOF'


def dfa_record(x):
    """DFA exponents of one record, dict name -> array channels x bands.

    'o1', 'o2', 'o3': orders 1 to 3 with window sizes up to a quarter of the series and the
    order-2 crossover for all three (claim dfa-orders-converge); 'o2_half': order 2 with window
    sizes up to half the series (variant of the claims file header); 'cross': the order-2
    crossover window size.
    """
    bp = band_power_series(x)
    out = {k: np.zeros(bp.shape[:2]) for k in ("o1", "o2", "o3", "o2_half", "cross")}
    for c in range(bp.shape[0]):
        for b in range(bp.shape[1]):
            y = bp[c, b]
            a2, n2, k2 = dfa_alpha(y, 2)
            out["o2"][c, b], out["cross"][c, b] = a2, n2
            out["o1"][c, b] = dfa_alpha(y, 1, cross_from=k2)[0]
            out["o3"][c, b] = dfa_alpha(y, 3, cross_from=k2)[0]
            out["o2_half"][c, b] = dfa_alpha(y, 2, top=2)[0]
    return out


def coherence_task(args):
    """Worker for a process pool: (x, reading, seed) -> (coh, valid, mean surrogate coherence)."""
    x, reading, sd = args
    coh, sur, valid = coherence_with_surrogates(x, reading, np.random.default_rng(sd))
    return coh, valid, sur.mean(axis=-1)


def wilcoxon_sites(rest, count):
    """Rest against count per site, Wilcoxon signed-rank (two-sided, SciPy default).

    rest, count: subjects x sites. Returns p (sites) and the difference of the medians, count
    minus rest (the direction, claims file header). Sites with all differences zero get p = 1.
    """
    p = np.ones(rest.shape[1])
    for k in range(rest.shape[1]):
        r, c = rest[:, k], count[:, k]
        ok = np.isfinite(r) & np.isfinite(c)
        if ok.sum() >= 2 and np.any(r[ok] != c[ok]):
            p[k] = stats.wilcoxon(r[ok], c[ok]).pvalue
    return p, np.nanmedian(count, axis=0) - np.nanmedian(rest, axis=0)


def mwu_sites(a, b):
    """Mann-Whitney U per site between two groups (two-sided); a variant, not in the paper."""
    p = np.ones(a.shape[1])
    for k in range(a.shape[1]):
        x, y = a[:, k], b[:, k]
        x, y = x[np.isfinite(x)], y[np.isfinite(y)]
        if len(x) >= 2 and len(y) >= 2:
            p[k] = stats.mannwhitneyu(x, y).pvalue
    return p


def site_rule(shows, opposite):
    """The claims file's site rule over the named sites (boolean arrays over them).

    reproduced: more than half show it and none shows a significant change the other way;
    partially_reproduced: at least one shows it but not more than half (or the opposite is seen);
    not_reproduced: none shows it.
    """
    n, k = len(shows), int(np.sum(shows))
    if k > n / 2 and not np.any(opposite):
        return "reproduced"
    if k >= 1:
        return "partially_reproduced"
    return "not_reproduced"
EOF
cd $TMPDIR && cat > feat.py <<'EOF'
import sys,time,pickle,resource; sys.path.insert(0,'entries/seleznov-2019')
import eegmat as E, numpy as np
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
t0=time.time()
sums=E.checksums(); info,_=E.subject_info(); subs=list(info.Subject)
NS=int(sys.argv[1]) if len(sys.argv)>1 else 36; subs=subs[:NS]
keys=[(s,st) for s in subs for st in E.STATES]
with ThreadPoolExecutor(4) as ex: recs=list(ex.map(lambda k:E.load_record(*k,sums),keys))
print('load',time.time()-t0)
X={k:r[0] for k,r in zip(keys,recs)}
t=time.time()
with ProcessPoolExecutor(4) as ex: dfa=list(ex.map(E.dfa_record,[X[k] for k in keys]))
print('dfa',time.time()-t)
t=time.time()
coh={}
with ProcessPoolExecutor(4) as ex:
  for sd in [0]:
    for r in E.WELCH:
      coh[(sd,r)]=list(ex.map(E.coherence_task,[(X[k],r,sd) for k in keys]))
print('coh',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
EOF
. venv/bin/activate && python feat.py 4
```

```
load 3.401695966720581
dfa 4.307712554931641
coh 21.27082133293152 0.279752
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cat tools/entry.py | grep -n "tag\|sanity" | head -30
```

```
Sun Dec 20 22:51:37 UTC 2026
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
[... 4 more lines not kept]
```

**Agent**

Data survey done: 36 subjects, rest files 182 s, count files 62 s, and the `Count quality` labels split 10 B / 26 G (paper and README: 12 / 24). Now writing the notebook.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb_src.py",
 "content": "# %% [markdown]\n# # Reproducing Seleznov et al. (2019) from PhysioNet eegmat 1.0.0\n#\n# **Paper.** Seleznov, Zyma, Kiyono, Tukaev, Popov, Chernykh and Shpenkov (2019), \"Detrended\n# Fluctuation, Coherence, and Spectral Power Analysis of Activation Rearrangement in EEG Dynamics\n# During Cognitive Workload\", Front. Hum. Neurosci. 13:270, doi:10.3389/fnhum.2019.00270. The\n# claims file (`claims/seleznov-2019.yaml`) was written from the version of record (Europe PMC,\n# PMC6694837): main text, Methods and legends; the paper has no supplement and links no code.\n#\n# **Dataset.** PhysioNet `eegmat`, \"EEG During Mental Arithmetic Tasks\", version 1.0.0,\n# doi:10.13026/c2jq1p. It is the only published version, and the dataset names this paper, so it\n# is pinned. Files are read from `https://physionet.org/files/eegmat/1.0.0/<path>` into memory and\n# each is checked against the SHA-256 of the version's `SHA256SUMS.txt` (printed in the data\n# check below). The EDF files are parsed by the helper `eegmat.py`.\n#\n# **Main choices** (details and passages in `eegmat.py` and the attempt record):\n# the analysed minute is the last 60 s of each rest file and the first 60 s of each count file\n# (Methods, Experiment Design); groups are the 12 subjects with the fewest subtractions (B) and\n# the other 24 (G), an assumption, as the dataset's `Count quality` column gives 10 and 26 (the\n# label grouping is shown as a variant throughout).\n#\n# | Claim | Tested |\n# |---|---|\n# | groups-task-performance | tested |\n# | dfa-orders-converge | tested |\n# | rest-psd-g-theta | tested |\n# | rest-psd-beta-groups | tested |\n# | rest-coherence-groups-similar | tested |\n# | rest-dfa-g-near-half | blocked (methods_underspecified), values shown |\n# | rest-dfa-b-theta | blocked (methods_underspecified), values shown |\n# | rest-dfa-b-beta | blocked (methods_underspecified), values shown |\n# | count-psd-g-theta1 | tested |\n# | count-psd-g-theta2 | tested |\n# | count-psd-g-beta1 | tested |\n# | count-coh-g-theta1 | tested |\n# | count-coh-g-theta2 | tested |\n# | count-coh-g-beta1 | tested |\n# | count-coh-g-beta2 | tested |\n# | count-dfa-g-theta | blocked (methods_underspecified), values shown |\n# | count-dfa-g-beta | blocked (methods_underspecified), values shown |\n# | count-psd-b-theta | tested |\n# | count-psd-b-beta | tested |\n# | count-dfa-b-theta | blocked (methods_underspecified), values shown |\n# | count-dfa-b-beta | blocked (methods_underspecified), values shown |\n# | count-coh-b-theta | tested |\n# | count-coh-b-beta | tested |\n# | dfa-largest-during-count | tested |\n# | dfa-g-stronger-theta-right | tested |\n# | rest-low-correlation-most-areas | tested |\n#\n# The DFA claims that rest on exponent levels are blocked because the DFA pipeline the paper\n# describes gives exponents near 2 for temporally uncorrelated input, where the paper's reference\n# for uncorrelated activity is 0.5 (section \"DFA reference level\").\n\n# %%\nimport sys, time, zlib, resource, itertools\nfrom concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport eegmat as E\n\nT0 = time.time()\nPAPER = \"seleznov-2019\"\nCH = E.CHANNELS\nCI = {c: i for i, c in enumerate(CH)}\nBN = list(E.BANDS)\npd.set_option(\"display.width\", 200)\nnp.set_printoptions(linewidth=180, precision=3, suppress=True)\n\n\ndef idx(sites):\n    return [CI[s] for s in sites]\n\n\n# %% [markdown]\n# ## Loading\n#\n# All 72 records (36 subjects, rest and count) are read whole into memory, checked against the\n# SHA-256 list, and cut to the analysed minute.\n\n# %%\nsums = E.checksums()\ninfo, info_sha = E.subject_info()\nassert info_sha == sums[\"subject-info.csv\"]\nsubjects = list(info[\"Subject\"])\nkeys = [(s, st) for s in subjects for st in E.STATES]\nwith ThreadPoolExecutor(4) as ex:\n    recs = list(ex.map(lambda k: E.load_record(*k, sums), keys))\nX = {k: r[0] for k, r in zip(keys, recs)}\nHDR = {k: r[1] for k, r in zip(keys, recs)}\nSHA = {f\"{k[0]}_{1 if k[1] == 'rest' else 2}.edf\": r[2] for k, r in zip(keys, recs)}\nNFULL = {k: r[3] for k, r in zip(keys, recs)}\nprint(f\"loaded {len(X)} records in {time.time() - T0:.0f} s\")\n\n# %% [markdown]\n# ## Data check\n\n# %% tags=[\"sanity\"]\nprint(\"files in SHA256SUMS.txt:\", len(sums), \"; EDF files read:\", len(SHA), \"; all SHA-256 match the list: True (checked on read)\")\nprint(\"subject-info.csv sha256\", info_sha)\nfor p in sorted(SHA):\n    print(p, SHA[p])\nprint(\"\\ncolumns of subject-info.csv:\", list(info.columns))\nprint(info.describe(include=\"all\").T[[\"count\", \"unique\", \"mean\", \"min\", \"max\"]])\nprint(\"\\nCount quality counts:\", info[\"Count quality\"].value_counts().to_dict())\nh0 = HDR[keys[0]]\nprint(\"\\nEDF signals:\", h0[\"labels\"])\nprint(\"units:\", sorted(set(u for h in HDR.values() for u in h[\"units\"][:19])))\nprint(\"samples per 1 s record:\", sorted(set(int(v) for h in HDR.values() for v in h[\"samples_per_record\"][:21])))\nprint(\"prefilter strings:\", sorted(set(p for h in HDR.values() for p in h[\"prefilter\"][:21])))\ndur = pd.DataFrame([(k[0], k[1], NFULL[k] / E.FS) for k in keys], columns=[\"subject\", \"state\", \"seconds\"])\nprint(\"\\nrecord durations (s) by state:\")\nprint(dur.groupby(\"state\")[\"seconds\"].agg([\"count\", \"min\", \"max\"]))\nann = set(h[\"annotations\"].replace(b\"\\x00\", b\"\") for h in HDR.values())\nprint(\"annotation channel: distinct contents after removing padding:\", len(ann), \"; example:\", sorted(ann, key=len)[0][:40])\namp = np.array([[np.ptp(X[k], axis=1).max(), X[k].std(axis=1).mean()] for k in keys])\nprint(\"\\nanalysed minute: shape\", X[keys[0]].shape, \"(channels x samples at\", E.FS, \"Hz)\")\nprint(f\"peak-to-peak max per record, uV: {amp[:, 0].min():.1f} to {amp[:, 0].max():.1f}; mean channel SD: {amp[:, 1].min():.1f} to {amp[:, 1].max():.1f}\")\n# duplicates: identical files, or identical analysed minutes, or near-identical channel SD profiles\nsd_prof = np.array([X[k].std(axis=1) for k in keys])\nr = np.corrcoef(np.log(sd_prof))\nnp.fill_diagonal(r, 0)\nprint(\"distinct EDF SHA-256:\", len(set(SHA.values())), \"of\", len(SHA))\ni, j = np.unravel_index(np.argmax(r), r.shape)\nprint(f\"highest correlation of log channel-SD profiles between two records: {r[i, j]:.4f} ({keys[i]}, {keys[j]})\")\nident = [(a, b) for a, b in itertools.combinations(keys, 2) if np.allclose(X[a][0, :5000], X[b][0, :5000])]\nprint(\"record pairs with identical first 10 s of Fp1:\", ident)\n# is the count file the continuation of the rest file? compare the last 2 s of rest with the first 2 s of count\ncont = [np.corrcoef(X[(s, 'rest')][:, -1000:].ravel(), X[(s, 'count')][:, :1000].ravel())[0, 1] for s in subjects]\nprint(f\"correlation of last 2 s of rest with first 2 s of count, per subject: {min(cont):.3f} to {max(cont):.3f}\")\n\n# %% [markdown]\n# Checks against the description. The paper and README give 19 sites, 500 Hz and linked-ear\n# reference: the files hold those 19 channels at 500 Hz in microvolts, plus an `A2-A1` channel,\n# an ECG channel and an empty annotation channel. The rest files hold 182 s and the count files\n# 62 s, where the README says \"All recordings are artifact-free EEG segments of 60 seconds\n# duration\"; the paper analysed the last minute of a 3 min rest and the first minute of the\n# task, consistent with these lengths. The README's \"high-pass filter with a 30 Hz cut-off\"\n# disagrees with the EDF headers (HP 0.5 Hz, LP 45 Hz) and with the theta power below; the\n# README names a file \"subjects_info.xlsx\" that is `subject-info.csv`. These are shown in the\n# cells tagged `finding-...`.\n#\n# State labels: the files carry no events, so the labels are the file suffixes. As a contrast\n# that cannot tell an offset but can tell swapped labels, occipital alpha (8 to 12 Hz), which is\n# expected to fall with mental arithmetic, is compared between rest and count; this is consistent\n# with the labels, not proof of them.\n\n# %%\nfrom scipy import signal\ndef alpha_power(x):\n    f, p = signal.welch(x, fs=E.FS, window=\"hamming\", nperseg=10 * E.FS)\n    return p[:, (f >= 8) & (f <= 12)].sum(axis=1)\nocc = idx([\"O1\", \"O2\"])\nalpha = np.array([[alpha_power(X[(s, st)])[occ].mean() for st in E.STATES] for s in subjects])\nw = stats.wilcoxon(alpha[:, 0], alpha[:, 1])\nprint(f\"occipital alpha rest > count in {np.sum(alpha[:, 0] > alpha[:, 1])} of 36 subjects; median ratio count/rest {np.median(alpha[:, 1] / alpha[:, 0]):.2f}; Wilcoxon p = {w.pvalue:.2g}\")\n\n# %% tags=[\"finding-group-sizes\"]\nimport io, fsspec\nq = pd.read_csv(io.BytesIO(fsspec.open(\"https://physionet.org/files/eegmat/1.0.0/subject-info.csv\", \"rb\").open().read()))\nprint(q.groupby(\"Count quality\")[\"Number of subtractions\"].agg([\"count\", \"mean\", \"std\", \"min\", \"max\"]))\nprint(\"README and paper: group B (0) 12 subjects, mean 7, SD 3.6; group G (1) 24 subjects, mean 21, SD 7.4\")\nprint(q.sort_values(\"Number of subtractions\")[[\"Subject\", \"Number of subtractions\", \"Count quality\"]].head(13).to_string(index=False))\n\n# %% tags=[\"finding-readme-filter\"]\nf, p = signal.welch(X[(\"Subject00\", \"rest\")], fs=E.FS, window=\"hamming\", nperseg=10 * E.FS)\nprint(\"EDF prefilter field:\", HDR[(\"Subject00\", \"rest\")][\"prefilter\"][0])\nprint(\"README: 'A high-pass filter with a 30 Hz cut-off frequency and a power line notch filter (50 Hz) were used.'\")\nfor lo, hi in [(1, 4), (4, 8), (8, 13), (13, 30), (30, 45)]:\n    print(f\"Subject00 rest, mean over channels of power {lo}-{hi} Hz: {p[:, (f >= lo) & (f < hi)].sum(axis=1).mean() * 0.1:.1f} uV^2\")\n\n# %% tags=[\"finding-readme-durations\"]\nprint(\"README: 'All recordings are artifact-free EEG segments of 60 seconds duration.'\")\nprint(dur.groupby(\"state\")[\"seconds\"].agg([\"count\", \"min\", \"max\"]))\nprint(\"README names 'subjects_info.xlsx'; the files listed in SHA256SUMS.txt that are not EDF:\", [p for p in sums if not p.endswith(\".edf\")])\nprint(\"Number of subtractions, values that are not whole numbers:\", int((q[\"Number of subtractions\"] % 1 != 0).sum()), \"of\", len(q))\n\n# %% [markdown]\n# ## Features\n#\n# PSD (Welch, two segment readings), DFA exponents of the spectrogram band power series (orders\n# 1 to 3, window sizes to a quarter and to half of the series), and coherence of the 171 pairs\n# with surrogate validity (two segment readings, five seeds). The coherence surrogates are drawn\n# once and shared by all coherence claims, with the seed of the first coherence claim in the\n# claims file, `rest-coherence-groups-similar`, and that seed plus 1000 to 4000.\n\n# %%\nt = time.time()\nS, NST = len(subjects), 2\nPSD = {r: np.array([[E.band_power(X[(s, st)], r) for st in E.STATES] for s in subjects]) for r in E.WELCH}  # subj x state x ch x band\nwith ProcessPoolExecutor(4) as ex:\n    dfa_list = list(ex.map(E.dfa_record, [X[k] for k in keys]))\nDFA = {name: np.array([d[name] for d in dfa_list]).reshape(S, NST, 19, 4) for name in dfa_list[0]}\nprint(f\"PSD and DFA in {time.time() - t:.0f} s\")\nCOH_SEED = zlib.crc32(f\"{PAPER}/rest-coherence-groups-similar\".encode())\nSEEDS = [COH_SEED + d for d in (0, 1000, 2000, 3000, 4000)]\nt = time.time()\nCOH, VAL, SUR = {}, {}, {}\nwith ProcessPoolExecutor(4) as ex:\n    for sd in SEEDS:\n        for r in E.WELCH:\n            out = list(ex.map(E.coherence_task, [(X[k], r, sd) for k in keys]))\n            COH[sd, r] = np.array([o[0] for o in out]).reshape(S, NST, 171, 4)\n            VAL[sd, r] = np.array([o[1] for o in out]).reshape(S, NST, 171, 4)\n            SUR[sd, r] = np.array([o[2] for o in out]).reshape(S, NST, 171, 4)\nprint(f\"coherence, 5 seeds x 2 readings, in {time.time() - t:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\nfor r in E.WELCH:\n    c = COH[SEEDS[0], r]\n    print(f\"{r}: coherence per band (median over subjects, states, pairs): {np.round(np.nanmedian(c, axis=(0, 1, 2)), 3)}; \"\n          f\"surrogate mean {np.round(np.nanmedian(SUR[SEEDS[0], r], axis=(0, 1, 2)), 3)}; \"\n          f\"valid fraction per band {np.round(VAL[SEEDS[0], r].mean(axis=(0, 1, 2)), 3)}\")\nprint(\"bands with no bin at 256 samples (1.95 Hz resolution):\", [b for k, b in enumerate(BN) if np.isnan(PSD['a_256_hann'][..., k]).all()])\nprint(\"valid fraction under each seed (10 s reading):\", [round(float(VAL[sd, 'b_10s_hamming'].mean()), 4) for sd in SEEDS])\nprint(\"valid fraction under each seed (256 reading, beta):\", [round(float(VAL[sd, 'a_256_hann'][..., 2:].mean()), 4) for sd in SEEDS])\nprint(\"ranges: PSD band power (10 s reading) uV^2\", np.nanmin(PSD['b_10s_hamming']), np.nanmax(PSD['b_10s_hamming']),\n      \"; DFA2 alpha\", DFA['o2'].min(), DFA['o2'].max(), \"; coherence\", np.nanmin(COH[SEEDS[0], 'b_10s_hamming']), np.nanmax(COH[SEEDS[0], 'b_10s_hamming']))\n\n# %% [markdown]\n# ## Groups\n#\n# Main grouping (assumption): subjects ranked by `Number of subtractions`, the 12 lowest are B\n# and the other 24 G, from the paper's \"we used the variation series (ranked series) of behavior\n# data as the basis of the grouping\" (Methods, Behavioral Data Analysis) and its group sizes.\n# Variant: the dataset's `Count quality` label (10 B, 26 G).\n\n# %%\nnsub = info[\"Number of subtractions\"].to_numpy()\norder = np.argsort(nsub, kind=\"stable\")\nrank_B = np.zeros(S, bool)\nrank_B[order[:12]] = True\nGROUPINGS = {\"rank\": {\"B\": rank_B, \"G\": ~rank_B},\n             \"label\": {\"B\": info[\"Count quality\"].to_numpy() == 0, \"G\": info[\"Count quality\"].to_numpy() == 1}}\nfor g, d in GROUPINGS.items():\n    print(g, {k: int(v.sum()) for k, v in d.items()}, \"B subjects:\", [subjects[i] for i in np.where(d[\"B\"])[0]])\nprint(\"subjects whose group differs between the two groupings:\", [subjects[i] for i in np.where(GROUPINGS[\"rank\"][\"B\"] != GROUPINGS[\"label\"][\"B\"])[0]])\n\n# %% [markdown]\n# ## groups-task-performance\n#\n# > Ranked by the number of arithmetic operations, the 36 subjects form a group for whom the task\n# > was difficult (B, 12 subjects, mean 7 operations, SD 3.6) and a group who managed it (G, 24\n# > subjects, mean 21 operations, SD 7.4).\n#\n# Readings (criterion): grouping (a) the `Count quality` label, (b) the 12 lowest ranked; count\n# (a) the column as given (the README calls it operations per 4 minutes), (b) per minute, the\n# column divided by 4. SD is the sample SD (ddof 1), with ddof 0 shown.\n\n# %% tags=[\"claim:groups-task-performance\"]\nexp = dict(nB=(12, 0), nG=(24, 0), mB=(7, 0.7), sB=(3.6, 0.36), mG=(21, 2.1), sG=(7.4, 0.74))\nrows = []\nfor gname in (\"label\", \"rank\"):\n    for cname, scale in ((\"as given\", 1.0), (\"per minute (/4)\", 0.25)):\n        v = nsub * scale\n        B, G = GROUPINGS[gname][\"B\"], GROUPINGS[gname][\"G\"]\n        m = dict(nB=B.sum(), nG=G.sum(), mB=v[B].mean(), sB=v[B].std(ddof=1), mG=v[G].mean(), sG=v[G].std(ddof=1))\n        ok = {k: abs(m[k] - exp[k][0]) <= exp[k][1] for k in exp}\n        rows.append(dict(grouping=gname, count=cname, **{k: round(float(m[k]), 2) for k in m},\n                         sB_ddof0=round(float(v[B].std()), 2), sG_ddof0=round(float(v[G].std()), 2),\n                         sizes_ok=ok[\"nB\"] and ok[\"nG\"], means_ok=ok[\"mB\"] and ok[\"mG\"], sds_ok=ok[\"sB\"] and ok[\"sG\"]))\nprint(pd.DataFrame(rows).to_string(index=False))\n\n# %% [markdown]\n# **Result: reproduced under the rank reading with the column as given.** The 12 lowest ranked\n# subjects have mean 7.16 and SD 3.76 subtractions and the other 24 mean 22.84 and SD 7.13, all\n# within tolerance. The dataset's own label gives 10 and 26 subjects (means 6.22 and 21.99), and\n# the per-minute reading gives means far below the paper's under either grouping.\n\n# %% [markdown]\n# ## Helpers for the claims\n\n# %%\ndef group_arr(arr, grouping, g):\n    return arr[GROUPINGS[grouping][g]]\n\n\ndef psd_values(reading, norm):\n    \"\"\"subj x state x ch x band; norm 'b' divides each subject's band power by its maximum over\n    the 19 channels and both states (claims file header, reading (b)).\"\"\"\n    a = PSD[reading].copy()\n    if norm == \"b\":\n        a = a / np.nanmax(a, axis=(1, 2), keepdims=True)\n    return a\n\n\nPSD_READINGS = [(r, n) for r in E.WELCH for n in (\"a\", \"b\")]\n\n\ndef psd_test(grouping, g, band, reading, norm):\n    a = group_arr(psd_values(reading, norm), grouping, g)[..., BN.index(band)]\n    return E.wilcoxon_sites(a[:, 0], a[:, 1])\n\n\ndef fmt_sites(p, d, sites=CH):\n    return \" \".join(f\"{s}:{'+' if d[CI[s]] > 0 else '-'}{'*' if p[CI[s]] < 0.05 else ''}(p={p[CI[s]]:.3f})\" for s in sites)\n\n\nFRONTAL = [\"Fp1\", \"Fp2\", \"F3\", \"F4\", \"Fz\", \"F7\", \"F8\"]\nTEMPORAL = [\"T3\", \"T4\", \"T5\", \"T6\"]\nPARIETAL = [\"P3\", \"P4\", \"Pz\"]\nLEFT = [\"Fp1\", \"F3\", \"F7\", \"C3\", \"T3\", \"P3\", \"T5\", \"O1\"]\nRIGHT = [\"Fp2\", \"F4\", \"F8\", \"C4\", \"T4\", \"P4\", \"T6\", \"O2\"]\nMID = [\"Fz\", \"Cz\", \"Pz\"]\nPNAME = [f\"{CH[i]}-{CH[j]}\" for i, j in E.PAIRS]\n\n\ndef coh_changes(grouping, g, band, reading, alpha, invalid, classing, sd):\n    \"\"\"Count against rest per pair: (p, median difference, significant mask with direction).\n\n    invalid: 'drop' leaves the subject out of that pair's test, 'zero' sets the value to 0.\n    classing: pairs drawn only when the class value is at least 0.3: 'count' the count median,\n    'max' the larger of the rest and count medians.\n    \"\"\"\n    b = BN.index(band)\n    c = group_arr(COH[sd, reading], grouping, g)[..., b].copy()\n    v = group_arr(VAL[sd, reading], grouping, g)[..., b]\n    c[~v] = np.nan if invalid == \"drop\" else 0.0\n    p, d = E.wilcoxon_sites(c[:, 0], c[:, 1])\n    med_r, med_c = np.nanmedian(c[:, 0], axis=0), np.nanmedian(c[:, 1], axis=0)\n    cls = med_c if classing == \"count\" else np.maximum(med_r, med_c)\n    sig = (p < alpha) & (cls >= 0.3)\n    return p, d, np.where(sig, np.sign(d), 0).astype(int)\n\n\ndef coh_readings(band):\n    rs = [\"b_10s_hamming\"] + ([\"a_256_hann\"] if band.startswith(\"beta\") else [])\n    return [dict(reading=r, alpha=a, invalid=i, classing=c) for r in rs for a in (0.0125, 0.05)\n            for i in (\"drop\", \"zero\") for c in (\"count\", \"max\")]\n\n\ndef rlabel(rd):\n    return f\"{rd['reading'][:1]}|p<{rd['alpha']}|{rd['invalid']}|{rd['classing']}\"\n\n\ndef site_counts(sig, direction):\n    cnt = np.zeros(19, int)\n    for k, (i, j) in enumerate(E.PAIRS):\n        if sig[k] == direction:\n            cnt[i] += 1\n            cnt[j] += 1\n    return cnt\n\n\ndef among_top(cnt, site, n=3):\n    srt = np.sort(cnt)[::-1]\n    return cnt[CI[site]] > 0 and cnt[CI[site]] >= srt[n - 1]\n\n\ndef pairs_with(sig, direction, A, B):\n    \"\"\"Significant pairs in the direction joining a site of A with a site of B.\"\"\"\n    out = []\n    for k, (i, j) in enumerate(E.PAIRS):\n        a, b = CH[i], CH[j]\n        if sig[k] == direction and ((a in A and b in B) or (a in B and b in A)):\n            out.append(PNAME[k])\n    return out\n\n\nRANK = [\"reproduced\", \"partially_reproduced\", \"not_reproduced\"]\n\n\ndef best(outs):\n    return min(outs, key=RANK.index)\n\n\ndef coh_claim(fn, groupings=(\"rank\", \"label\")):\n    \"\"\"Evaluate a coherence claim function fn(sig_by_band, rd) -> outcome over every reading and\n    seed; print the main-seed table and the outcome per seed.\"\"\"\n    res = {}\n    for gp in groupings:\n        for sd in SEEDS:\n            outs = []\n            for rd in coh_readings(\"beta1\"):\n                sig = {}\n                for band in BN:\n                    if rd[\"reading\"] == \"a_256_hann\" and band.startswith(\"theta\"):\n                        continue\n                    sig[band] = coh_changes(gp, fn.group, band, sd=sd, **rd)[2]\n                outs.append((rlabel(rd), fn(sig, rd, verbose=(sd == SEEDS[0] and gp == \"rank\"))))\n            res[gp, sd] = outs\n    for gp in groupings:\n        per_seed = [best([o for _, o in res[gp, sd] if o is not None]) for sd in SEEDS]\n        print(f\"grouping {gp}: best outcome over readings, per seed {SEEDS}: {per_seed}\")\n    print(\"main seed, rank grouping, outcome per reading:\")\n    for lab, o in res[\"rank\", SEEDS[0]]:\n        if o is not None:\n            print(\"  \", lab, o)\n    return res\n\n# %% [markdown]\n# ## DFA reference level\n#\n# The paper reads alpha = 0.5 as an uncorrelated signal and reports resting values close to\n# 0.5. The DFA pipeline of the Methods (10 s Hamming spectrogram advanced by 0.1 s, band power\n# series, DFA2, AIC crossover) is run here on white Gaussian noise in place of EEG, and DFA2 on a\n# white series of the same length, to give the pipeline's own value for uncorrelated activity.\n\n# %% tags=[\"dfa-reference\"]\nrng_ref = np.random.default_rng(zlib.crc32(f\"{PAPER}/rest-dfa-g-near-half\".encode()))\nnoise = rng_ref.standard_normal((19, 60 * E.FS))\ndn = E.dfa_record(noise)\nprint(\"white-noise input, DFA2 alpha median per band (quarter-length windows):\", np.round(np.median(dn[\"o2\"], axis=0), 2), \"range\", np.round(dn[\"o2\"].min(), 2), np.round(dn[\"o2\"].max(), 2))\nprint(\"white-noise input, DFA2 alpha median per band (half-length windows):\", np.round(np.median(dn[\"o2_half\"], axis=0), 2))\nprint(\"crossover window sizes (frames of 0.1 s), white-noise input:\", np.unique(dn[\"cross\"]))\nw = rng_ref.standard_normal((200, 501))\naw = [E.dfa_alpha(y)[0] for y in w]\nprint(f\"DFA2 on 200 white series of 501 points: median alpha {np.median(aw):.3f} (range {min(aw):.2f} to {max(aw):.2f})\")\nprint(\"EEG, DFA2 alpha median over all subjects, states, channels per band:\", np.round(np.median(DFA['o2'], axis=(0, 1, 2)), 2),\n      \"; 5th to 95th percentile\", np.round(np.percentile(DFA['o2'], [5, 95]), 2))\nprint(\"EEG, crossover window sizes, median\", np.median(DFA['cross']), \"range\", DFA['cross'].min(), DFA['cross'].max())\nprint(\"EEG, fraction of exponents in 0.4 to 0.9 (the range of the paper's values):\", round(float(np.mean((DFA['o2'] > 0.4) & (DFA['o2'] < 0.9))), 4))\n\n# %% [markdown]\n# The pipeline gives about 2 for uncorrelated EEG-like input, because 10 s windows advanced by\n# 0.1 s make neighbouring band power values share 99% of their samples; DFA itself gives 0.5 on\n# a white series. The EEG exponents lie in the same range as the noise. The paper's values (0.5\n# to 0.85) cannot come from this pipeline, and no reading of the Methods that is workable on one\n# minute gives them (the literal \"0.1 s overlap\" leaves 6 frames). The claims whose criteria\n# compare exponents with the paper's levels are blocked as `methods_underspecified`; their group\n# values are printed in the next section. Claims that compare exponents between states, groups or\n# DFA orders are tested on this pipeline, as an assumption.\n\n# %% [markdown]\n# ## DFA claims blocked for the reference level\n#\n# rest-dfa-g-near-half, rest-dfa-b-theta, rest-dfa-b-beta, count-dfa-g-theta, count-dfa-g-beta,\n# count-dfa-b-theta, count-dfa-b-beta. The group median exponent per site (rank grouping, DFA2,\n# quarter-length windows) and the rest against count Wilcoxon test per site are printed, so\n# that the parts that do not depend on the level can be read.\n\n# %% tags=[\"claim:rest-dfa-g-near-half\", \"claim:rest-dfa-b-theta\", \"claim:rest-dfa-b-beta\", \"claim:count-dfa-g-theta\", \"claim:count-dfa-g-beta\", \"claim:count-dfa-b-theta\", \"claim:count-dfa-b-beta\"]\nfor g in (\"G\", \"B\"):\n    a = group_arr(DFA[\"o2\"], \"rank\", g)\n    for b, band in enumerate(BN):\n        med = np.median(a[..., b], axis=0)\n        p, d = E.wilcoxon_sites(a[:, 0, :, b], a[:, 1, :, b])\n        print(f\"group {g} {band}: rest median {np.round(med[0], 2)}\")\n        print(f\"          count median {np.round(med[1], 2)}\")\n        print(f\"          count-rest: {fmt_sites(p, d)}\")\nprint(\"sites in order:\", CH)\na = group_arr(DFA[\"o2\"], \"rank\", \"G\")\nprint(\"count-dfa-g-beta, beta2 count median: highest site\", CH[int(np.argmax(np.median(a[:, 1, :, 3], axis=0)))])\nfor g in (\"G\", \"B\"):\n    a = group_arr(DFA[\"o2\"], \"rank\", g)\n    print(f\"group {g}: sites with rest median in 0.45-0.55, any band: {int(np.sum((np.median(a[:, 0], axis=0) > 0.45) & (np.median(a[:, 0], axis=0) < 0.55)))} of 76\")\n\n# %% [markdown]\n# **Result: blocked.** Every group median exponent is between about 1.5 and 2.5, the range the\n# same pipeline gives for white noise, so the paper's levels (0.5, 0.7, 0.75, 0.85) cannot be\n# compared; no site has a resting median between 0.45 and 0.55.\n\n# %% [markdown]\n# ## dfa-orders-converge\n#\n# > For the band-power series, the log-log DFA plots of orders 1, 2 and 3 converge to the same\n# > slope at large window sizes, so the long-range exponent is estimated consistently by\n# > second-order DFA.\n#\n# Criterion: the median long-range alpha of DFA1 and of DFA3, with the order-2 crossover, each\n# within 10% of that of DFA2, over all subjects, channels, bands and states.\n\n# %% tags=[\"claim:dfa-orders-converge\"]\nm = {o: float(np.median(DFA[o])) for o in (\"o1\", \"o2\", \"o3\")}\nprint(\"median long-range alpha: DFA1 %.3f, DFA2 %.3f, DFA3 %.3f\" % (m[\"o1\"], m[\"o2\"], m[\"o3\"]))\nprint(\"DFA1/DFA2 %.3f, DFA3/DFA2 %.3f\" % (m[\"o1\"] / m[\"o2\"], m[\"o3\"] / m[\"o2\"]))\nfor b, band in enumerate(BN):\n    print(band, \"medians\", [round(float(np.median(DFA[o][..., b])), 3) for o in (\"o1\", \"o2\", \"o3\")])\nprint(\"per-series ratio DFA1/DFA2 median %.3f (IQR %.3f to %.3f); DFA3/DFA2 median %.3f (IQR %.3f to %.3f)\" % (\n    np.median(DFA[\"o1\"] / DFA[\"o2\"]), *np.percentile(DFA[\"o1\"] / DFA[\"o2\"], [25, 75]),\n    np.median(DFA[\"o3\"] / DFA[\"o2\"]), *np.percentile(DFA[\"o3\"] / DFA[\"o2\"], [25, 75])))\nprint(\"white-noise input: DFA2 median\", round(float(np.median(dn[\"o2\"])), 3), \"DFA1\", round(float(np.median(dn[\"o1\"])), 3), \"DFA3\", round(float(np.median(dn[\"o3\"])), 3))\n\n# %% [markdown]\n# ## rest-psd-g-theta\n#\n# > At rest, group G shows marked theta power in fronto-central regions, mainly in theta2, with\n# > high theta2 power at T3 and T6, while in group B theta power in both subbands is not\n# > prominent.\n#\n# Theta bands have no bin at 256 samples, so only the 10 s segment reading is run. (a) absolute:\n# G resting theta2 median above B at T3, T6, F3, Fz, F4, C3, Cz, C4, by the site rule (the\n# opposite direction counts when a Mann-Whitney U test finds B higher at p < 0.05); (b)\n# normalized maps: in G resting theta2 medians at least the count medians at those sites, and in\n# B resting theta1 and theta2 medians below the count medians at most of the 19 sites.\n\n# %% tags=[\"claim:rest-psd-g-theta\"]\nNAMED = [\"T3\", \"T6\", \"F3\", \"Fz\", \"F4\", \"C3\", \"Cz\", \"C4\"]\nfor gp in (\"rank\", \"label\"):\n    for norm in (\"a\", \"b\"):\n        a = psd_values(\"b_10s_hamming\", norm)\n        G, B = group_arr(a, gp, \"G\"), group_arr(a, gp, \"B\")\n        t2 = BN.index(\"theta2\")\n        mg, mb = np.median(G[:, 0, :, t2], axis=0), np.median(B[:, 0, :, t2], axis=0)\n        pm = E.mwu_sites(G[:, 0, :, t2], B[:, 0, :, t2])\n        shows = (mg > mb)[idx(NAMED)]\n        opp = ((pm < 0.05) & (mb > mg))[idx(NAMED)]\n        oa = E.site_rule(shows, opp)\n        # reading (b)\n        gr, gc = np.median(G[:, 0, :, t2], axis=0), np.median(G[:, 1, :, t2], axis=0)\n        g_ok = (gr >= gc)[idx(NAMED)]\n        ob_g = E.site_rule(g_ok, np.zeros(1, bool))\n        b_low = [int(np.sum(np.median(B[:, 0, :, k], axis=0) < np.median(B[:, 1, :, k], axis=0))) for k in (0, 1)]\n        ob = ob_g if all(n > 9.5 for n in b_low) else (\"partially_reproduced\" if ob_g != \"not_reproduced\" else \"not_reproduced\")\n        print(f\"[{gp}, PSD norm {norm}] (a) G>B theta2 rest at {int(shows.sum())}/8 named sites, MWU p<0.05 at {int(np.sum((pm < 0.05)[idx(NAMED)]))}, B significantly higher at {int(opp.sum())} -> {oa}\")\n        print(f\"     G/B median ratio at named sites: {dict(zip(NAMED, np.round((mg / mb)[idx(NAMED)], 2)))}\")\n        print(f\"   (b) G rest >= count theta2 at {int(g_ok.sum())}/8 named sites; B rest < count at {b_low[0]} (theta1) and {b_low[1]} (theta2) of 19 sites -> {ob}\")\n\n# %% [markdown]\n# ## rest-psd-beta-groups\n#\n# > At rest, group G has significantly higher beta1 and beta2 power (read as higher than group B)\n# > in both hemispheres, beta1 prevailing in left frontal, posterior frontal and occipital areas\n# > and beta2 in the right hemisphere; in group B beta1 forms a focus in left posterior\n# > parieto-temporal and both occipital regions and beta2 is spread over central and right\n# > frontal regions.\n#\n# Level: (a) G resting median above B at more than half of the 19 sites in both beta bands; (b)\n# the same with a Mann-Whitney U test at p < 0.05. Topography, read on each group's resting\n# median map: \"the sites of highest power are among\" a set is taken here as at least two of the\n# three highest sites in the set (the highest site alone is printed too); G beta2: right sites\n# above their left mirrors at more than 4 of the 8 pairs.\n\n# %% tags=[\"claim:rest-psd-beta-groups\"]\nTOPO = {(\"G\", \"beta1\"): [\"F3\", \"F7\", \"Fp1\", \"C3\", \"O1\", \"O2\"], (\"B\", \"beta1\"): [\"T5\", \"P3\", \"O1\", \"O2\"],\n        (\"B\", \"beta2\"): [\"Cz\", \"C3\", \"C4\", \"F4\", \"F8\", \"Fp2\"]}\nsummary = []\nfor gp in (\"rank\", \"label\"):\n    for r, norm in PSD_READINGS:\n        a = psd_values(r, norm)\n        G, B = group_arr(a, gp, \"G\"), group_arr(a, gp, \"B\")\n        lev_a, lev_b = [], []\n        for band in (\"beta1\", \"beta2\"):\n            k = BN.index(band)\n            mg, mb = np.median(G[:, 0, :, k], axis=0), np.median(B[:, 0, :, k], axis=0)\n            pm = E.mwu_sites(G[:, 0, :, k], B[:, 0, :, k])\n            lev_a.append(int(np.sum(mg > mb)))\n            lev_b.append(int(np.sum((pm < 0.05) & (mg > mb))))\n        parts = {}\n        for (g, band), sites in TOPO.items():\n            med = np.median((G if g == \"G\" else B)[:, 0, :, BN.index(band)], axis=0)\n            top = [CH[i] for i in np.argsort(med)[::-1][:3]]\n            parts[f\"{g} {band}\"] = (sum(s in sites for s in top) >= 2, top)\n        med = np.median(G[:, 0, :, BN.index(\"beta2\")], axis=0)\n        rgt = int(np.sum(med[idx(RIGHT)] > med[idx(LEFT)]))\n        parts[\"G beta2 right>left\"] = (rgt > 4, f\"{rgt}/8 pairs\")\n        level = (lev_a[0] > 9.5 and lev_a[1] > 9.5) or (lev_b[0] > 9.5 and lev_b[1] > 9.5)\n        ntop = sum(v[0] for v in parts.values())\n        out = \"reproduced\" if level and ntop >= 3 else (\"partially_reproduced\" if level else \"not_reproduced\")\n        summary.append((gp, r, norm, out))\n        print(f\"[{gp}, {r}, norm {norm}] G>B median at {lev_a} of 19 sites (beta1, beta2); MWU p<0.05 with G higher at {lev_b}; topography {parts} -> {out}\")\nfor gp in (\"rank\", \"label\"):\n    print(gp, \"best over readings:\", best([o for g, *_, o in summary if g == gp]))\n\n# %% [markdown]\n# ## rest-coherence-groups-similar\n#\n# > Coherence topography is similar (read as similar between groups G and B) in both theta and\n# > beta bands, with no significant difference between the groups.\n#\n# Mann-Whitney U per pair and band between G and B at p < 0.0125 on valid coherences (invalid\n# values left out), states (a) rest, (b) rest and count. Reproduced when in every band no more\n# than 5% of the 171 pairs (8 pairs) differ.\n\n# %% tags=[\"claim:rest-coherence-groups-similar\"]\ndef groups_similar(gp, sd, reading, verbose=False):\n    out = {}\n    for st, stname in enumerate(E.STATES):\n        n = []\n        for b, band in enumerate(BN):\n            c = COH[sd, reading][..., b].copy()\n            if np.isnan(c).all():\n                n.append(None)\n                continue\n            c[~VAL[sd, reading][..., b]] = np.nan\n            p = E.mwu_sites(group_arr(c, gp, \"G\")[:, st], group_arr(c, gp, \"B\")[:, st])\n            n.append(int(np.sum(p < 0.0125)))\n        out[stname] = n\n    ok_a = all(v is None or v <= 8 for v in out[\"rest\"])\n    ok_b = ok_a and all(v is None or v <= 8 for v in out[\"count\"])\n    return out, ok_a, ok_b\nfor gp in (\"rank\", \"label\"):\n    for reading in (\"b_10s_hamming\", \"a_256_hann\"):\n        res = [groups_similar(gp, sd, reading) for sd in SEEDS]\n        out, ok_a, ok_b = res[0]\n        print(f\"[{gp}, {reading}] pairs differing at p<0.0125 per band {BN}: {out}; (a) rest within 5%: {ok_a}; (b) rest and count: {ok_b}\")\n        print(f\"     over seeds: (a) {[r[1] for r in res]}, (b) {[r[2] for r in res]}; rest counts {[r[0]['rest'] for r in res]}\")\nc = COH[SEEDS[0], \"b_10s_hamming\"]\nfor b, band in enumerate(BN):\n    mg = np.median(group_arr(c, \"rank\", \"G\")[:, 0, :, b], axis=0)\n    mb = np.median(group_arr(c, \"rank\", \"B\")[:, 0, :, b], axis=0)\n    print(f\"{band}: rest G median map vs B median map over 171 pairs, Pearson r = {np.corrcoef(mg, mb)[0, 1]:.3f}; median G-B {np.median(mg - mb):+.3f}\")\n\n# %% [markdown]\n# ## count-psd-g-theta1\n#\n# > During the task, group G increases theta1 power only in orbito-frontal and central areas of\n# > both hemispheres and in the left temporal region (F7, T3, T5).\n#\n# Wilcoxon, count against rest, group G, theta1 (10 s segments). Named sites (a) Fp1, Fp2, C3,\n# Cz, C4, F7, T3, T5; (b) with F3, F4, Fz. \"Shows it\" is a significant increase; no significant\n# increase at more than two sites outside the named ones.\n\n# %% tags=[\"claim:count-psd-g-theta1\"]\nSETS = {\"a\": [\"Fp1\", \"Fp2\", \"C3\", \"Cz\", \"C4\", \"F7\", \"T3\", \"T5\"], \"b\": [\"Fp1\", \"Fp2\", \"C3\", \"Cz\", \"C4\", \"F7\", \"T3\", \"T5\", \"F3\", \"F4\", \"Fz\"]}\nouts = {}\nfor gp in (\"rank\", \"label\"):\n    for norm in (\"a\", \"b\"):\n        p, d = psd_test(gp, \"G\", \"theta1\", \"b_10s_hamming\", norm)\n        inc, dec = (p < 0.05) & (d > 0), (p < 0.05) & (d < 0)\n        for sname, sites in SETS.items():\n            o = E.site_rule(inc[idx(sites)], dec[idx(sites)])\n            outside = [c for c in CH if c not in sites and inc[CI[c]]]\n            if o == \"reproduced\" and len(outside) > 2:\n                o = \"partially_reproduced\"\n            outs[gp, norm, sname] = o\n            print(f\"[{gp}, norm {norm}, sites {sname}] significant increases at named {int(inc[idx(sites)].sum())}/{len(sites)}, decreases {int(dec[idx(sites)].sum())}, increases outside {outside} -> {o}\")\n        if gp == \"rank\":\n            print(\"   \", fmt_sites(p, d))\nfor gp in (\"rank\", \"label\"):\n    print(gp, \"best:\", best([o for k, o in outs.items() if k[0] == gp]))\n\n# %% [markdown]\n# ## count-psd-g-theta2\n#\n# > During the task, theta2 power decreases in group G.\n\n# %% tags=[\"claim:count-psd-g-theta2\"]\nouts = {}\nfor gp in (\"rank\", \"label\"):\n    for norm in (\"a\", \"b\"):\n        p, d = psd_test(gp, \"G\", \"theta2\", \"b_10s_hamming\", norm)\n        nfall = int(np.sum(d < 0)); ndec = int(np.sum((p < 0.05) & (d < 0))); ninc = int(np.sum((p < 0.05) & (d > 0)))\n        o = \"reproduced\" if nfall > 9.5 and ndec >= 1 and ninc == 0 else (\"partially_reproduced\" if nfall > 9.5 and ndec == 0 else \"not_reproduced\")\n        outs[gp, norm] = o\n        print(f\"[{gp}, norm {norm}] count median below rest at {nfall}/19 sites; significant decreases {ndec}, increases {ninc}; median change range {d.min():.2f} to {d.max():.2f} uV^2 (norm a) -> {o}\")\n        if gp == \"rank\":\n            print(\"   \", fmt_sites(p, d))\nfor gp in (\"rank\", \"label\"):\n    print(gp, \"best:\", best([o for k, o in outs.items() if k[0] == gp]))\n\n# %% [markdown]\n# ## count-psd-g-beta1\n#\n# > During the task, group G forms a centre of increased beta1 power in posterior regions (O1,\n# > T5, P3 and T6).\n\n# %% tags=[\"claim:count-psd-g-beta1\"]\nSITES = [\"O1\", \"T5\", \"P3\", \"T6\"]\nouts = {}\nfor gp in (\"rank\", \"label\"):\n    for r, norm in PSD_READINGS:\n        p, d = psd_test(gp, \"G\", \"beta1\", r, norm)\n        inc, dec = (p < 0.05) & (d > 0), (p < 0.05) & (d < 0)\n        o = E.site_rule(inc[idx(SITES)], dec[idx(SITES)])\n        outs[gp, r, norm] = o\n        print(f\"[{gp}, {r}, norm {norm}] {fmt_sites(p, d, SITES)}; significant increases over all 19 sites: {[c for c in CH if inc[CI[c]]]}; decreases {[c for c in CH if dec[CI[c]]]} -> {o}\")\nfor gp in (\"rank\", \"label\"):\n    print(gp, \"best:\", best([o for k, o in outs.items() if k[0] == gp]))\n\n# %% [markdown]\n# ## Coherence claims, group G\n#\n# Each coherence claim is evaluated under every reading of the header: segment length (10 s; 256\n# samples for beta only), threshold (p < 0.0125 or p < 0.05), invalid values (left out or set to\n# 0) and which median is classed for the 0.3 floor (count, or the larger of rest and count). The\n# outcome is the best over readings (\"under one reading\"), under the claim's seed; the five\n# seeds are printed.\n#\n# ### count-coh-g-theta1\n#\n# > During the task, group G shows theta1 coherence increases centred on T3 and O2.\n\n# %% tags=[\"claim:count-coh-g-theta1\"]\ndef f_g_theta1(sig, rd, verbose=False):\n    s = sig.get(\"theta1\")\n    if s is None:\n        return None\n    ninc, ndec = int(np.sum(s > 0)), int(np.sum(s < 0))\n    cnt = site_counts(s, 1)\n    t3, o2 = among_top(cnt, \"T3\"), among_top(cnt, \"O2\")\n    o = \"reproduced\" if ninc > ndec and t3 and o2 else (\"partially_reproduced\" if ninc > ndec and (t3 or o2) else \"not_reproduced\")\n    if verbose:\n        top = sorted(zip(cnt, CH), reverse=True)[:4]\n        print(f\"  {rlabel(rd)}: increases {ninc}, decreases {ndec}; most increased sites {top}; T3 {cnt[CI['T3']]}, O2 {cnt[CI['O2']]}\")\n    return o\nf_g_theta1.group = \"G\"\n_ = coh_claim(f_g_theta1)\n\n# %% [markdown]\n# ### count-coh-g-theta2\n#\n# > During the task, group G shows significant theta2 coherence decreases between frontal sites\n# > and for F3 and Fz with T5.\n\n# %% tags=[\"claim:count-coh-g-theta2\"]\ndef f_g_theta2(sig, rd, verbose=False):\n    s = sig.get(\"theta2\")\n    if s is None:\n        return None\n    ff_dec, ff_inc = pairs_with(s, -1, FRONTAL, FRONTAL), pairs_with(s, 1, FRONTAL, FRONTAL)\n    t5 = [p for p in (\"F3-T5\", \"Fz-T5\") if s[PNAME.index(p)] < 0]\n    p1, p2 = len(ff_dec) >= 1 and not ff_inc, len(t5) >= 1\n    o = \"reproduced\" if p1 and p2 else (\"partially_reproduced\" if p1 or p2 else \"not_reproduced\")\n    if verbose:\n        print(f\"  {rlabel(rd)}: frontal-frontal decreases {ff_dec}, increases {ff_inc}; F3/Fz-T5 decreases {t5}; all changes: {int(np.sum(s != 0))}\")\n    return o\nf_g_theta2.group = \"G\"\n_ = coh_claim(f_g_theta2)\n\n# %% [markdown]\n# ### count-coh-g-beta1\n#\n# > During the task, group G shows beta1 coherence increases between the right occipital area and\n# > parietal, temporal and frontal sites of both hemispheres, and decreases within frontal sites\n# > and between T5 and frontal sites.\n\n# %% tags=[\"claim:count-coh-g-beta1\"]\ndef f_g_beta1(sig, rd, verbose=False):\n    s = sig[\"beta1\"]\n    o2 = pairs_with(s, 1, [\"O2\"], CH)\n    partners = [p.replace(\"O2\", \"\").strip(\"-\") for p in o2]\n    has = lambda grp: any(x in grp for x in partners)\n    p1 = has(PARIETAL) and has(TEMPORAL) and has(FRONTAL) and has(LEFT) and has(RIGHT)\n    ff, t5f = pairs_with(s, -1, FRONTAL, FRONTAL), pairs_with(s, -1, [\"T5\"], FRONTAL)\n    p2 = len(ff) >= 1 and len(t5f) >= 1\n    o = \"reproduced\" if p1 and p2 else (\"partially_reproduced\" if p1 or p2 else \"not_reproduced\")\n    if verbose:\n        print(f\"  {rlabel(rd)}: O2 increased with {partners}; frontal-frontal decreases {ff}; T5-frontal decreases {t5f}; all increases {int(np.sum(s > 0))}, decreases {int(np.sum(s < 0))}\")\n    return o\nf_g_beta1.group = \"G\"\n_ = coh_claim(f_g_beta1)\n\n# %% [markdown]\n# ### count-coh-g-beta2\n#\n# > During the task, the only beta2 coherence change in group G is a decrease between Fp1 and Fz.\n\n# %% tags=[\"claim:count-coh-g-beta2\"]\ndef f_g_beta2(sig, rd, verbose=False):\n    s = sig[\"beta2\"]\n    fz = s[PNAME.index(\"Fp1-Fz\")] < 0\n    others = [PNAME[k] + (\"+\" if s[k] > 0 else \"-\") for k in np.where(s != 0)[0] if PNAME[k] != \"Fp1-Fz\"]\n    o = \"reproduced\" if fz and len(others) <= 1 else (\"partially_reproduced\" if fz else \"not_reproduced\")\n    if verbose:\n        print(f\"  {rlabel(rd)}: Fp1-Fz decrease {fz}; other changed pairs {len(others)}: {others[:12]}\")\n    return o\nf_g_beta2.group = \"G\"\n_ = coh_claim(f_g_beta2)\nfor gp in (\"rank\",):\n    for r in (\"b_10s_hamming\", \"a_256_hann\"):\n        c = group_arr(COH[SEEDS[0], r], gp, \"G\")[..., 3]\n        k = PNAME.index(\"Fp1-Fz\")\n        print(f\"{r}: G Fp1-Fz beta2 coherence, rest median {np.median(c[:, 0, k]):.3f}, count median {np.median(c[:, 1, k]):.3f}, Wilcoxon p = {stats.wilcoxon(c[:, 0, k], c[:, 1, k]).pvalue:.3f}\")\n\n# %% [markdown]\n# ## count-psd-b-theta\n#\n# > During the task, read as group B, theta1 power rises with a dominance of left hemispheric and\n# > central areas, and theta2 activation is focused on right central sites (F4, C4, Fz).\n#\n# Group B, with group G as the claims file's second reading. Theta1: the fraction of left and\n# midline sites with a significant increase above the fraction of right sites. Theta2: F4, C4, Fz\n# the three largest increases of the median, or significant increases at more than half of them.\n\n# %% tags=[\"claim:count-psd-b-theta\"]\nouts = {}\nfor gp in (\"rank\", \"label\"):\n    for g in (\"B\", \"G\"):\n        for norm in (\"a\", \"b\"):\n            p1, d1 = psd_test(gp, g, \"theta1\", \"b_10s_hamming\", norm)\n            inc1 = (p1 < 0.05) & (d1 > 0)\n            fl, fr = inc1[idx(LEFT + MID)].mean(), inc1[idx(RIGHT)].mean()\n            t1 = fl > fr\n            p2, d2 = psd_test(gp, g, \"theta2\", \"b_10s_hamming\", norm)\n            top3 = [CH[i] for i in np.argsort(d2)[::-1][:3]]\n            inc2 = (p2 < 0.05) & (d2 > 0)\n            t2 = set(top3) == {\"F4\", \"C4\", \"Fz\"} or E.site_rule(inc2[idx([\"F4\", \"C4\", \"Fz\"])], ((p2 < 0.05) & (d2 < 0))[idx([\"F4\", \"C4\", \"Fz\"])]) == \"reproduced\"\n            o = \"reproduced\" if t1 and t2 else (\"partially_reproduced\" if t1 or t2 else \"not_reproduced\")\n            outs[gp, g, norm] = o\n            print(f\"[{gp}, group {g}, norm {norm}] theta1 significant increases: left+midline {inc1[idx(LEFT + MID)].sum()}/11, right {inc1[idx(RIGHT)].sum()}/8 -> {t1}; \"\n                  f\"theta2 three largest increases {top3}, significant increases at F4,C4,Fz {inc2[idx(['F4', 'C4', 'Fz'])].tolist()} -> {t2}; {o}\")\n            if gp == \"rank\" and norm == \"a\":\n                print(\"    theta1:\", fmt_sites(p1, d1))\n                print(\"    theta2:\", fmt_sites(p2, d2))\nfor gp in (\"rank\", \"label\"):\n    for g in (\"B\", \"G\"):\n        print(gp, g, \"best:\", best([o for k, o in outs.items() if k[:2] == (gp, g)]))\n\n# %% [markdown]\n# ## count-psd-b-beta\n#\n# > During the task, read as group B, beta1 power falls significantly in frontal areas and is\n# > highest in parieto-occipital areas with a left dominance, and beta2 power rises with maxima at\n# > C3 and T6 and minima in inferior frontal and right occipital sites (F7, Fp1, F8, Fp2, O2).\n#\n# Beta1: significant decreases at frontal sites by the site rule, and the site with the largest\n# count median (or the largest increase) among P3, Pz, P4, O1, O2 with P3 above P4 and O1 above O2\n# in that measure. Beta2: median increases at more than half of the sites, C3 and T6 among the\n# three largest and F7, Fp1, F8, Fp2, O2 among the six smallest, in the change or in the count map.\n\n# %% tags=[\"claim:count-psd-b-beta\"]\nPOST = [\"P3\", \"Pz\", \"P4\", \"O1\", \"O2\"]\nouts = {}\nfor gp in (\"rank\", \"label\"):\n    for g in (\"B\", \"G\"):\n        for r, norm in PSD_READINGS:\n            a = group_arr(psd_values(r, norm), gp, g)\n            p1, d1 = psd_test(gp, g, \"beta1\", r, norm)\n            fr = E.site_rule(((p1 < 0.05) & (d1 < 0))[idx(FRONTAL)], ((p1 < 0.05) & (d1 > 0))[idx(FRONTAL)])\n            post_ok = []\n            for name, vals in ((\"count\", np.median(a[:, 1, :, 2], axis=0)), (\"change\", d1)):\n                post_ok.append(CH[int(np.argmax(vals))] in POST and vals[CI[\"P3\"]] > vals[CI[\"P4\"]] and vals[CI[\"O1\"]] > vals[CI[\"O2\"]])\n            b1 = fr == \"reproduced\" and any(post_ok)\n            p2, d2 = psd_test(gp, g, \"beta2\", r, norm)\n            b2s = []\n            for name, vals in ((\"change\", d2), (\"count\", np.median(a[:, 1, :, 3], axis=0))):\n                srt = [CH[i] for i in np.argsort(vals)[::-1]]\n                b2s.append({\"C3\", \"T6\"} <= set(srt[:3]) and {\"F7\", \"Fp1\", \"F8\", \"Fp2\", \"O2\"} <= set(srt[-6:]))\n            b2 = np.sum(d2 > 0) > 9.5 and any(b2s)\n            o = \"reproduced\" if b1 and b2 else (\"partially_reproduced\" if b1 or b2 else \"not_reproduced\")\n            outs[gp, g, r, norm] = o\n            print(f\"[{gp}, {g}, {r}, norm {norm}] beta1 frontal decreases {int(((p1 < 0.05) & (d1 < 0))[idx(FRONTAL)].sum())}/7 ({fr}), posterior max/left (count, change) {post_ok}; \"\n                  f\"beta2 increases at {int(np.sum(d2 > 0))}/19, three largest change {[CH[i] for i in np.argsort(d2)[::-1][:3]]}, six smallest {[CH[i] for i in np.argsort(d2)[:6]]}, ranks ok (change, count) {b2s} -> {o}\")\nfor gp in (\"rank\", \"label\"):\n    for g in (\"B\", \"G\"):\n        print(gp, g, \"best:\", best([o for k, o in outs.items() if k[:2] == (gp, g)]))\n\n# %% [markdown]\n# ## Coherence claims, group B\n#\n# ### count-coh-b-theta\n#\n# > During the task, group B shows a marked decrease of frontal theta coherence in both subbands,\n# > mainly left prefrontal and strongest in theta2, with foci at Fp1 and T5.\n\n# %% tags=[\"claim:count-coh-b-theta\"]\ndef f_b_theta(sig, rd, verbose=False):\n    if \"theta1\" not in sig:\n        return None\n    n = {}\n    for band in (\"theta1\", \"theta2\"):\n        s = sig[band]\n        n[band] = (len(pairs_with(s, -1, FRONTAL, CH)), len(pairs_with(s, 1, FRONTAL, CH)))\n    p1 = all(d > i for d, i in n.values()) and n[\"theta2\"][0] > n[\"theta1\"][0]\n    cnt = site_counts(sig[\"theta2\"], -1)\n    p2 = among_top(cnt, \"Fp1\") and among_top(cnt, \"T5\")\n    o = \"reproduced\" if p1 and p2 else (\"partially_reproduced\" if p1 else \"not_reproduced\")\n    if verbose:\n        print(f\"  {rlabel(rd)}: frontal pairs (decreases, increases) {n}; theta2 most decreased sites {sorted(zip(cnt, CH), reverse=True)[:4]}\")\n    return o\nf_b_theta.group = \"B\"\n_ = coh_claim(f_b_theta)\n\n# %% [markdown]\n# ### count-coh-b-beta\n#\n# > During the task, group B shows beta coherence decreases only in the left fronto-temporal\n# > region, and in beta2 significant increases of interhemispheric fronto-temporal coherence and\n# > among right anterior sites (Fp2, F8, T4).\n#\n# Reading (a): B count against rest. Reading (b): the B change against the G change per pair,\n# Mann-Whitney U at the same threshold (not in the paper). Part 1 needs at least one decrease,\n# and every decrease joining two of Fp1, F3, F7, T3, T5.\n\n# %% tags=[\"claim:count-coh-b-beta\"]\nLFT = [\"Fp1\", \"F3\", \"F7\", \"T3\", \"T5\"]\nLF, RF = [s for s in FRONTAL if s in LEFT], [s for s in FRONTAL if s in RIGHT]\nLT, RT = [\"T3\", \"T5\"], [\"T4\", \"T6\"]\n\n\ndef b_beta_parts(s1, s2):\n    decs = [PNAME[k] for s in (s1, s2) for k in np.where(s < 0)[0]]\n    p1 = len(decs) >= 1 and all(all(x in LFT for x in d.split(\"-\")) for d in decs)\n    inter = pairs_with(s2, 1, LF, RT) + pairs_with(s2, 1, RF, LT)\n    rant = [p for p in (\"Fp2-F8\", \"F8-T4\", \"Fp2-T4\") if s2[PNAME.index(p)] > 0]\n    p2 = len(inter) >= 1 and len(rant) >= 1\n    return p1, p2, decs, inter, rant\n\n\ndef f_b_beta(sig, rd, verbose=False):\n    p1, p2, decs, inter, rant = b_beta_parts(sig[\"beta1\"], sig[\"beta2\"])\n    o = \"reproduced\" if p1 and p2 else (\"partially_reproduced\" if p1 or p2 else \"not_reproduced\")\n    if verbose:\n        print(f\"  (a) {rlabel(rd)}: decreases {decs[:10]}{'...' if len(decs) > 10 else ''} ({len(decs)}); beta2 interhemispheric fronto-temporal increases {inter}; right anterior increases {rant}\")\n    return o\nf_b_beta.group = \"B\"\nres_a = coh_claim(f_b_beta)\n\n\ndef diff_sig(gp, band, sd, reading, alpha, invalid, classing):\n    b = BN.index(band)\n    c = COH[sd, reading][..., b].copy()\n    c[~VAL[sd, reading][..., b]] = np.nan if invalid == \"drop\" else 0.0\n    ch = c[:, 1] - c[:, 0]\n    G, B = group_arr(ch, gp, \"G\"), group_arr(ch, gp, \"B\")\n    p = E.mwu_sites(B, G)\n    d = np.nanmedian(B, axis=0) - np.nanmedian(G, axis=0)\n    cr = np.maximum(np.nanmedian(group_arr(c, gp, \"B\")[:, 0], axis=0), np.nanmedian(group_arr(c, gp, \"B\")[:, 1], axis=0)) if classing == \"max\" else np.nanmedian(group_arr(c, gp, \"B\")[:, 1], axis=0)\n    return np.where((p < alpha) & (cr >= 0.3), np.sign(d), 0).astype(int)\nprint(\"reading (b), B change against G change (Mann-Whitney U):\")\nfor gp in (\"rank\", \"label\"):\n    per_seed = []\n    for sd in SEEDS:\n        outs = []\n        for rd in coh_readings(\"beta1\"):\n            s1, s2 = diff_sig(gp, \"beta1\", sd, **rd), diff_sig(gp, \"beta2\", sd, **rd)\n            p1, p2, decs, inter, rant = b_beta_parts(s1, s2)\n            o = \"reproduced\" if p1 and p2 else (\"partially_reproduced\" if p1 or p2 else \"not_reproduced\")\n            outs.append(o)\n            if sd == SEEDS[0] and gp == \"rank\":\n                print(f\"  (b) {rlabel(rd)}: lower in B {decs[:8]} ({len(decs)}); beta2 interhemispheric fronto-temporal higher in B {inter}; right anterior {rant} -> {o}\")\n        per_seed.append(best(outs))\n    print(f\"grouping {gp}, reading (b), best per seed: {per_seed}\")\n\n# %% [markdown]\n# ## dfa-largest-during-count\n#\n# > DFA topographies are comparable across theta and beta bands, and DFA exponents are largest\n# > during the task in both groups.\n#\n# Largest during the task, (a) the highest group median over the 19 sites higher at count than at\n# rest, (b) the median over sites of the group medians higher at count; in at least three of\n# four subbands in each group. Comparable: the mean Pearson correlation over the 19 sites between\n# the theta and beta subband median maps (four pairs) of each group and state is positive.\n\n# %% tags=[\"claim:dfa-largest-during-count\"]\nfor dname in (\"o2\", \"o2_half\"):\n    for gp in (\"rank\", \"label\"):\n        res = {}\n        for rdg in (\"a\", \"b\"):\n            okg = {}\n            for g in (\"G\", \"B\"):\n                med = np.median(group_arr(DFA[dname], gp, g), axis=0)  # state x ch x band\n                agg = med.max(axis=1) if rdg == \"a\" else np.median(med, axis=1)\n                okg[g] = (int(np.sum(agg[1] > agg[0])), np.round(agg, 3).tolist())\n            res[rdg] = okg\n        cors = []\n        for g in (\"G\", \"B\"):\n            med = np.median(group_arr(DFA[dname], gp, g), axis=0)\n            for st in range(2):\n                for tb in (0, 1):\n                    for bb in (2, 3):\n                        cors.append(np.corrcoef(med[st, :, tb], med[st, :, bb])[0, 1])\n        mc = float(np.mean(cors))\n        outs = []\n        for rdg in (\"a\", \"b\"):\n            both = all(res[rdg][g][0] >= 3 for g in (\"G\", \"B\"))\n            one = any(res[rdg][g][0] >= 3 for g in (\"G\", \"B\"))\n            outs.append(\"reproduced\" if both and mc > 0 else (\"partially_reproduced\" if one and mc > 0 else \"not_reproduced\"))\n        print(f\"[{dname}, {gp}] subbands with count > rest: (a) max over sites G {res['a']['G'][0]}/4, B {res['a']['B'][0]}/4; (b) median over sites G {res['b']['G'][0]}/4, B {res['b']['B'][0]}/4; mean theta-beta map correlation {mc:.3f} (range {min(cors):.2f} to {max(cors):.2f}) -> (a) {outs[0]}, (b) {outs[1]}\")\n        if gp == \"rank\" and dname == \"o2\":\n            for rdg in (\"a\", \"b\"):\n                for g in (\"G\", \"B\"):\n                    print(f\"    ({rdg}) {g} [rest per band, count per band]: {res[rdg][g][1]}\")\n\n# %% [markdown]\n# ## dfa-g-stronger-theta-right\n#\n# > Long-term temporal correlations during the task are stronger in group G than in group B,\n# > especially in theta, mainly in right temporal, parietal and occipital regions.\n#\n# Count; G median above B median in theta1 and theta2 at more than half of T4, T6, P4, O2.\n\n# %% tags=[\"claim:dfa-g-stronger-theta-right\"]\nRS = [\"T4\", \"T6\", \"P4\", \"O2\"]\nfor dname in (\"o2\", \"o2_half\"):\n    for gp in (\"rank\", \"label\"):\n        ok = []\n        for band in (\"theta1\", \"theta2\"):\n            k = BN.index(band)\n            G, B = group_arr(DFA[dname], gp, \"G\")[:, 1, :, k], group_arr(DFA[dname], gp, \"B\")[:, 1, :, k]\n            mg, mb = np.median(G, axis=0), np.median(B, axis=0)\n            pm = E.mwu_sites(G, B)\n            n = int(np.sum((mg > mb)[idx(RS)]))\n            ok.append(n > 2)\n            print(f\"[{dname}, {gp}] {band}: G>B at {n}/4 of {RS}; G-B {np.round((mg - mb)[idx(RS)], 3)}; MWU p {np.round(pm[idx(RS)], 3)}; G>B at {int(np.sum(mg > mb))}/19 sites overall\")\n        print(\"   ->\", \"reproduced\" if all(ok) else (\"partially_reproduced\" if any(ok) else \"not_reproduced\"))\n\n# %% [markdown]\n# ## rest-low-correlation-most-areas\n#\n# > At rest the brain shows low long-range temporal correlation in most cortical areas in both\n# > groups, though group B has high exponents in posterior and partly anterior regions in theta\n# > and beta.\n#\n# Reading (a): resting group median below the count median at more than half of the sites, in\n# both groups in at least three of four subbands. Reading (b), 0.4 to 0.6, rests on the level the\n# reference check rules out and is printed only. Second part: in B, more than half of O1, O2, Pz,\n# T5 (by the site rule) have resting medians above the median over all sites, in at least three\n# of four subbands (the criterion names no count of subbands for this part; three of four is\n# taken as for the first part).\n\n# %% tags=[\"claim:rest-low-correlation-most-areas\"]\nPS = [\"O1\", \"O2\", \"Pz\", \"T5\"]\nfor dname in (\"o2\", \"o2_half\"):\n    for gp in (\"rank\", \"label\"):\n        n_a, n_b = {}, {}\n        for g in (\"G\", \"B\"):\n            med = np.median(group_arr(DFA[dname], gp, g), axis=0)\n            n_a[g] = [int(np.sum(med[0, :, b] < med[1, :, b])) for b in range(4)]\n            n_b[g] = [int(np.sum((med[0, :, b] > 0.4) & (med[0, :, b] < 0.6))) for b in range(4)]\n        medB = np.median(group_arr(DFA[dname], gp, \"B\"), axis=0)[0]\n        post = [int(np.sum(medB[idx(PS), b] > np.median(medB[:, b]))) for b in range(4)]\n        p1 = all(sum(n > 9.5 for n in n_a[g]) >= 3 for g in (\"G\", \"B\"))\n        p2 = sum(n > 2 for n in post) >= 3\n        o = \"reproduced\" if p1 and p2 else (\"partially_reproduced\" if p1 else \"not_reproduced\")\n        print(f\"[{dname}, {gp}] (a) sites with rest < count per band: G {n_a['G']}, B {n_a['B']}; (b) sites in 0.4-0.6 at rest: G {n_b['G']}, B {n_b['B']}; \"\n              f\"B rest O1,O2,Pz,T5 above the site median per band: {post}/4 -> {o}\")\n\n# %% [markdown]\n# ## Summary\n#\n# | Claim | Outcome |\n# |---|---|\n# | groups-task-performance | reproduced (rank grouping) |\n#\n# (Filled in after the run; see the attempt record.)\n\n# %%\nprint(f\"total runtime {(time.time() - T0) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb_src.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('nb_src.py').read()
s=s.replace('''def coh_changes(grouping, g, band, reading, alpha, invalid, classing, sd):''','''_CC = {}


def coh_changes(grouping, g, band, reading, alpha, invalid, classing, sd):
    key = (grouping, g, band, reading, alpha, invalid, classing, sd)
    if key not in _CC:
        _CC[key] = _coh_changes(*key)
    return _CC[key]


def _coh_changes(grouping, g, band, reading, alpha, invalid, classing, sd):''')
open('nb_src.py','w').write(s)
EOF
cat > mknb.py <<'EOF'
import sys, re, nbformat
src=open(sys.argv[1]).read()
cells=[]
for block in re.split(r'^# %%', src, flags=re.M)[1:]:
    head, _, body = block.partition('\n')
    body=body.strip('\n')
    if '[markdown]' in head:
        cells.append(nbformat.v4.new_markdown_cell('\n'.join(l[2:] if l.startswith('# ') else l.lstrip('#') for l in body.splitlines())))
    else:
        c=nbformat.v4.new_code_cell(body)
        m=re.search(r'tags=(\[.*\])', head)
        if m: c.metadata['tags']=eval(m.group(1))
        cells.append(c)
nb=nbformat.v4.new_notebook(cells=cells)
nb.metadata['kernelspec']={"name":"python3","display_name":"Python 3","language":"python"}
nbformat.write(nb, sys.argv[2])
EOF
sed 's/for d in (0, 1000, 2000, 3000, 4000)\]/for d in (0,)]/' nb_src.py > dev_src.py
. venv/bin/activate && python mknb.py dev_src.py dev.ipynb && cp entries/seleznov-2019/eegmat.py . && date -u && time jupyter nbconvert --to notebook --execute dev.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | tail -5
```

```
Sun Dec 20 22:54:56 UTC 2026

Available subcommands: execute kernel kernelspec migrate run troubleshoot
trust

Jupyter command `jupyter-nbconvert` not found.

real	0m0.095s
user	0m0.086s
sys	0m0.012s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > runnb.py <<'EOF'
import sys, nbformat, time
from nbclient import NotebookClient
nb=nbformat.read(sys.argv[1],4)
t=time.time()
try:
    NotebookClient(nb, timeout=3600, kernel_name='python3', resources={'metadata':{'path':'.'}}).execute()
finally:
    nbformat.write(nb, sys.argv[2]); print('time', time.time()-t)
    for c in nb.cells:
        if c.cell_type=='code':
            for o in c.get('outputs',[]):
                if o.output_type=='stream': print(o.text[:20000])
                elif o.output_type=='error': print('ERROR', o.ename, o.evalue)
                elif 'text/plain' in o.get('data',{}): print(o['data']['text/plain'][:3000])
EOF
python runnb.py dev.ipynb dev_out.ipynb > dev_log.txt 2>&1; tail -c 3000 dev_log.txt
```

```
2.038, 1.842]]
[o2, label] subbands with count > rest: (a) max over sites G 2/4, B 4/4; (b) median over sites G 2/4, B 3/4; mean theta-beta map correlation 0.001 (range -0.56 to 0.50) -> (a) partially_reproduced, (b) partially_reproduced
[o2_half, rank] subbands with count > rest: (a) max over sites G 2/4, B 3/4; (b) median over sites G 2/4, B 2/4; mean theta-beta map correlation -0.027 (range -0.45 to 0.40) -> (a) not_reproduced, (b) not_reproduced
[o2_half, label] subbands with count > rest: (a) max over sites G 1/4, B 2/4; (b) median over sites G 1/4, B 1/4; mean theta-beta map correlation -0.058 (range -0.44 to 0.21) -> (a) not_reproduced, (b) not_reproduced

[o2, rank] theta1: G>B at 1/4 of ['T4', 'T6', 'P4', 'O2']; G-B [-0.046  0.217 -0.011 -0.226]; MWU p [0.374 0.557 0.7   0.306]; G>B at 4/19 sites overall
[o2, rank] theta2: G>B at 2/4 of ['T4', 'T6', 'P4', 'O2']; G-B [-0.217  0.427 -0.114  0.654]; MWU p [0.45  0.45  0.801 0.039]; G>B at 3/19 sites overall
   -> not_reproduced
[o2, label] theta1: G>B at 0/4 of ['T4', 'T6', 'P4', 'O2']; G-B [-0.329 -0.084 -0.089 -0.222]; MWU p [0.093 0.874 0.297 0.427]; G>B at 5/19 sites overall
[o2, label] theta2: G>B at 2/4 of ['T4', 'T6', 'P4', 'O2']; G-B [-0.122  0.119 -0.141  0.577]; MWU p [0.874 0.791 0.685 0.108]; G>B at 3/19 sites overall
   -> not_reproduced
[o2_half, rank] theta1: G>B at 3/4 of ['T4', 'T6', 'P4', 'O2']; G-B [ 0.034 -0.07   0.05   0.076]; MWU p [0.75  0.88  0.392 0.322]; G>B at 14/19 sites overall
[o2_half, rank] theta2: G>B at 0/4 of ['T4', 'T6', 'P4', 'O2']; G-B [-0.096 -0.085 -0.11  -0.342]; MWU p [0.801 1.    0.119 0.005]; G>B at 7/19 sites overall
   -> partially_reproduced
[o2_half, label] theta1: G>B at 3/4 of ['T4', 'T6', 'P4', 'O2']; G-B [-0.015  0.019  0.118  0.213]; MWU p [0.93  0.818 0.197 0.163]; G>B at 13/19 sites overall
[o2_half, label] theta2: G>B at 1/4 of ['T4', 'T6', 'P4', 'O2']; G-B [ 0.039 -0.085 -0.186 -0.31 ]; MWU p [0.764 0.93  0.059 0.023]; G>B at 11/19 sites overall
   -> pa
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n ERROR dev_log.txt; head -c 30000 dev_log.txt | sed -n '1,400p' | cut -c1-400 | grep -v "^Subject[0-9]*_[12].edf"
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
time 289.5155062675476
loaded 72 records in 11 s

files in SHA256SUMS.txt: 75 ; EDF files read: 72 ; all SHA-256 match the list: True (checked on read)
subject-info.csv sha256 09c5951145d9f6a170ed7e01957406010ff549127ccf96ad7a2ead9fb0e018de

columns of subject-info.csv: ['Subject', 'Age', 'Gender', 'Recording year', 'Number of subtractions', 'Count quality']
                       count unique         mean     min     max
Subject                   36     36          NaN     NaN     NaN
Age                     36.0    NaN        18.25    16.0    26.0
Gender                    36      2          NaN     NaN     NaN
Recording year          36.0    NaN  2010.611111  2010.0  2012.0
Number of subtractions  36.0    NaN    17.612222     1.0   34.59
Count quality           36.0    NaN     0.722222     0.0     1.0

Count quality counts: {1: 26, 0: 10}

EDF signals: ['EEG Fp1', 'EEG Fp2', 'EEG F3', 'EEG F4', 'EEG F7', 'EEG F8', 'EEG T3', 'EEG T4', 'EEG C3', 'EEG C4', 'EEG T5', 'EEG T6', 'EEG P3', 'EEG P4', 'EEG O1', 'EEG O2', 'EEG Fz', 'EEG Cz', 'EEG Pz', 'EEG A2-A1', 'ECG ECG', 'EDF Annotations']
units: ['uV']
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && tail -c +30000 dev_log.txt | grep -v "^  [ab]|" | cut -c1-600 | head -150
```

```
nt64(5), 'O1'), (np.int64(5), 'F4'), (np.int64(5), 'F3')]; T3 2, O2 3

grouping rank: best outcome over readings, per seed [4178344788]: ['not_reproduced']
grouping label: best outcome over readings, per seed [4178344788]: ['not_reproduced']
main seed, rank grouping, outcome per reading:
   b|p<0.0125|drop|count not_reproduced
   b|p<0.0125|drop|max not_reproduced
   b|p<0.0125|zero|count not_reproduced
   b|p<0.0125|zero|max not_reproduced
   b|p<0.05|drop|count not_reproduced
   b|p<0.05|drop|max not_reproduced
   b|p<0.05|zero|count not_reproduced
   b|p<0.05|zero|max not_reproduced

grouping rank: best outcome over readings, per seed [4178344788]: ['partially_reproduced']
grouping label: best outcome over readings, per seed [4178344788]: ['partially_reproduced']
main seed, rank grouping, outcome per reading:
   b|p<0.0125|drop|count partially_reproduced
   b|p<0.0125|drop|max partially_reproduced
   b|p<0.0125|zero|count partially_reproduced
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -E "^  b\|p<0.05\|drop\|count|^  b\|p<0.0125\|drop\|count|^  a\|p<0.0125\|drop\|count|^  \(b\)|grouping rank, reading|\[o2, rank\]|^    \((a|b)\)" dev_log.txt | cut -c1-450
```

```
b|p<0.0125|drop|count: increases 5, decreases 0; most increased sites [(np.int64(2), 'O1'), (np.int64(2), 'F3'), (np.int64(1), 'Pz'), (np.int64(1), 'P4')]; T3 0, O2 0
  b|p<0.05|drop|count: increases 23, decreases 0; most increased sites [(np.int64(6), 'C4'), (np.int64(5), 'O1'), (np.int64(5), 'F3'), (np.int64(4), 'P4')]; T3 2, O2 3
  b|p<0.0125|drop|count: frontal-frontal decreases ['F4-F8'], increases []; F3/Fz-T5 decreases []; all changes: 2
  b|p<0.05|drop|count: frontal-frontal decreases ['Fp1-F3', 'Fp2-F4', 'Fp2-Fz', 'F4-F8', 'Fz-F8'], increases []; F3/Fz-T5 decreases []; all changes: 10
  b|p<0.0125|drop|count: O2 increased with []; frontal-frontal decreases ['Fp1-Fp2', 'Fp1-F3', 'Fp1-F4', 'Fp1-Fz', 'Fp1-F7', 'Fp2-F4', 'Fp2-Fz', 'Fp2-F8', 'F3-F7']; T5-frontal decreases []; all increases 0, decreases 9
  b|p<0.05|drop|count: O2 increased with []; frontal-frontal decreases ['Fp1-Fp2', 'Fp1-F3', 'Fp1-F4', 'Fp1-Fz', 'Fp1-F7', 'Fp2-F3', 'Fp2-F4', 'Fp2-Fz', 'Fp2-F8', 'F3-Fz', 'F3-F7', 'F4-F7', 'F4-F8', 'Fz-F7', 'Fz-F8']; T5-frontal decreases []; all increases 0, decreases 18
  a|p<0.0125|drop|count: O2 increased with []; frontal-frontal decreases ['Fp1-F3', 'Fp1-F4', 'Fp1-Fz', 'Fp1-F7', 'Fp2-F4', 'Fp2-Fz', 'Fp2-F8', 'F3-Fz', 'F3-F7', 'Fz-F7', 'Fz-F8']; T5-frontal decreases []; all increases 0, decreases 11
  b|p<0.0125|drop|count: Fp1-Fz decrease False; other changed pairs 3: ['Fp1-F3-', 'Fp1-F7-', 'F3-Fz-']
  b|p<0.05|drop|count: Fp1-Fz decrease True; other changed pairs 5: ['Fp1-F3-', 'Fp1-F4-', 'Fp1-F7-', 'F3-Fz-', 'T4-T6-']
  a|p<0.0125|drop|count: Fp1-Fz decrease False; other changed pairs 2: ['Fp1-F3-', 'Fp1-F7-']
  b|p<0.0125|drop|count: frontal pairs (decreases, increases) {'theta1': (2, 0), 'theta2': (3, 0)}; theta2 most decreased sites [(np.int64(3), 'Fp1'), (np.int64(1), 'Fz'), (np.int64(1), 'F4'), (np.int64(1), 'F3')]
  b|p<0.05|drop|count: frontal pairs (decreases, increases) {'theta1': (3, 3), 'theta2': (9, 0)}; theta2 most decreased sites [(np.int64(
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && python3 - <<'EOF'
s=open('nb_src.py').read()
rep=[
("import eegmat as E\n","import warnings\nimport eegmat as E\n\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\n"),
("top = sorted(zip(cnt, CH), reverse=True)[:4]","top = sorted(zip(cnt.tolist(), CH), reverse=True)[:4]"),
("theta2 most decreased sites {sorted(zip(cnt, CH), reverse=True)[:4]}","theta2 most decreased sites {sorted(zip(cnt.tolist(), CH), reverse=True)[:4]}"),
("post_ok.append(CH[int(np.argmax(vals))] in POST and","post_ok.append(bool(CH[int(np.argmax(vals))] in POST) and bool("),
("vals[CI[\"O1\"]] > vals[CI[\"O2\"]])","vals[CI[\"O1\"]] > vals[CI[\"O2\"]]))"),
("""    decs = [PNAME[k] for s in (s1, s2) for k in np.where(s < 0)[0]]
    p1 = len(decs) >= 1 and all(all(x in LFT for x in d.split("-")) for d in decs)""",
"""    decs = [f"{bn}:{PNAME[k]}" for bn, s in (("b1", s1), ("b2", s2)) for k in np.where(s < 0)[0]]
    p1 = len(decs) >= 1 and all(all(x in LFT for x in d.split(":")[1].split("-")) for d in decs)"""),
("""print("README names 'subjects_info.xlsx'""","""print("rest file durations other than 182 s:", {k[0]: NFULL[k] / E.FS for k in keys if k[1] == "rest" and NFULL[k] != 182 * E.FS})
print("README names 'subjects_info.xlsx'"""),
]
for a,b in rep:
    assert a in s, a
    s=s.replace(a,b)
open('nb_src.py','w').write(s)
EOF
grep -n "post_ok.append" -A1 nb_src.py
```

```
Sun Dec 20 23:00:30 UTC 2026
826:                post_ok.append(bool(CH[int(np.argmax(vals))] in POST) and bool( vals[CI["P3"]] > vals[CI["P4"]] and vals[CI["O1"]] > vals[CI["O2"]]))
827-            b1 = fr == "reproduced" and any(post_ok)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > results.py <<'EOF'
R = {
"claim:dfa-orders-converge": """**Result: not reproduced.** The median long-range exponent is 1.52 for DFA1, 1.94 for DFA2 and 2.90 for DFA3 (ratios 0.78 and 1.49 to DFA2), so the orders do not agree within 10%. White-noise input gives the same pattern (1.49, 1.95, 2.97), so the difference comes from the smoothing of the band power series, on which the paper's pipeline places the fit.""",
"claim:rest-psd-g-theta": """**Result: partially reproduced.** Under reading (a), the G resting theta2 median is above B at 3 of the 8 named sites (T3, F3, C3 with raw power), with no site significant by the Mann-Whitney variant; under reading (b), G resting theta2 is at least the count value at 6 of 8 sites (8 of 8 with subject-normalized power), but B resting theta is below count at only 10 and 6 of 19 sites, not most. No reading meets the full criterion, and every reading meets part of it.""",
"claim:rest-psd-beta-groups": """**Result: not reproduced.** The level fails under every reading: the G resting median is above B at 7 and 4 of 19 sites (beta1, beta2) at best, and no site has G significantly higher by the Mann-Whitney test. The topographic parts hold under the rank grouping (all four parts in each segment reading), but the criterion requires the level.""",
"claim:rest-coherence-groups-similar": """**Result: reproduced.** At most 3 of 171 pairs differ between the groups in any band at p < 0.0125, in rest and in count, under both segment readings, both groupings and all five seeds; the resting median maps of G and B correlate at r = 0.96 to 0.98.""",
"claim:count-psd-g-theta1": """**Result: partially reproduced.** Theta1 power rises significantly at Fp1, Fp2 and F7 of the named sites (3 of 8, or 4 of 11 with Fz under reading (b)), not at more than half; no named site falls significantly. With raw power two sites outside the named ones (Fz and F8, or F8 alone under reading (b)) rise significantly as well.""",
"claim:count-psd-g-theta2": """**Result: not reproduced.** Theta2 power does fall at 13 of 19 sites, significantly at 7 (P3, P4, Pz, O1, O2, T3, T6), but it rises significantly at Fp1 (p = 0.018; and Fp2 with normalized power), and the criterion allows no significant increase.""",
"claim:count-psd-g-beta1": """**Result: partially reproduced.** Of O1, T5, P3 and T6, only T5 rises significantly, and only with 10 s segments and raw power; O1 and P3 fall significantly under the same reading, and under the other three readings none of the four sites rises. In group G beta1 power falls at most sites (significantly at 7 to 13 of 19).""",
"claim:count-coh-g-theta1": """**Result: not reproduced.** Theta1 coherence increases (5 pairs at p < 0.0125, 23 to 24 at p < 0.05) and does not decrease, but T3 and O2 are not among the three sites with the most increased pairs under any reading (T3 2 and O2 3 pairs at p < 0.05, where C4, O1 and F3 have 5 to 6).""",
"claim:count-coh-g-theta2": """**Result: partially reproduced.** Frontal-frontal theta2 coherence decreases significantly (F4-F8 at p < 0.0125; five pairs at p < 0.05) with no frontal-frontal increase, but neither F3-T5 nor Fz-T5 decreases significantly under any reading.""",
"claim:count-coh-g-beta1": """**Result: not reproduced.** No pair with O2 increases significantly in beta1 under any reading (no beta1 increase at all), while frontal-frontal pairs decrease (9 to 18 pairs) and no T5-frontal pair does, so neither part holds in full.""",
"claim:count-coh-g-beta2": """**Result: partially reproduced.** Fp1-Fz beta2 coherence falls (rest median 0.479, count 0.440, Wilcoxon p = 0.018 with 10 s segments; p = 0.019 with 256 samples), significant at p < 0.05 but not at the Bonferroni level, and under the p < 0.05 readings 4 to 5 other pairs change as well (more than the one allowed).""",
"claim:count-psd-b-theta": """**Result: partially reproduced, under the claims file's second reading of the group.** In group B (the main reading) no site has a significant theta1 increase and F4, C4 and Fz are not the largest theta2 increases (C4 falls significantly), so neither part holds. In group G the theta1 part holds (significant increases at 3 of 11 left and midline sites against 2 of 8 right ones) and the theta2 part does not.""",
"claim:count-psd-b-beta": """**Result: not reproduced.** Beta1 falls significantly at 3 of 7 frontal sites in group B (not more than half), and the beta2 ranks do not hold: beta2 rises at 5 or 6 of 19 sites at most with raw power, and C3 is not among the three largest increases under any reading. The same holds in group G.""",
"claim:count-coh-b-theta": """**Result: partially reproduced.** In group B frontal theta coherence decreases more than it increases in both subbands, more in theta2 (3 against 2 pairs at p < 0.0125; 9 against 3 at p < 0.05), with Fp1 the site with the most decreased theta2 pairs, but T5 is not among the three most decreased sites under any reading.""",
"claim:count-coh-b-beta": """**Result: not reproduced.** Beta coherence decreases in group B join frontal sites of both hemispheres (for example Fp2-F8 and Fp2-F4), not only left fronto-temporal ones, and no beta2 pair increases significantly, under reading (a); under reading (b) no pair differs between the B and G changes.""",
"claim:dfa-largest-during-count": """**Result: not reproduced.** With the paper's pipeline (quarter-length windows), count exceeds rest in 2 of 4 subbands in G and 3 of 4 in B under both readings, and the mean correlation between theta and beta exponent maps is about 0 (-0.03 with the rank grouping), so the comparable-topography part fails as well.""",
"claim:dfa-g-stronger-theta-right": """**Result: not reproduced.** During the task the G median exponent exceeds B at 1 of 4 (theta1) and 2 of 4 (theta2) of T4, T6, P4, O2, and at 4 and 3 of the 19 sites overall. With half-length windows theta1 holds (3 of 4) and theta2 does not (0 of 4).""",
"claim:rest-low-correlation-most-areas": """**Result: not reproduced.** Resting exponents are below the count exponents at more than half of the sites in only 2 of 4 subbands in G (12 and 13 sites in theta2 and beta2) and 2 of 4 in B; no resting group median lies in 0.4 to 0.6; and the B posterior sites exceed the site median in only one subband.""",
}
s=open('nb_src.py').read()
import re
parts=re.split(r'(?m)^(?=# %%)', s)
out=[]
for p in parts:
    out.append(p)
    m=re.match(r'# %% tags=\[(.*)\]', p)
    if m:
        tags=eval('['+m.group(1)+']')
        for t in tags:
            if t in R:
                out.append('# %% [markdown]\n' + '\n'.join('# '+l for l in R[t].split('\n')) + '\n\n')
                break
open('nb_src.py','w').write(''.join(out))
print(sum(1 for t in R if t in s))
EOF
python3 results.py
```

```
18
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('nb_src.py').read()
rep=[("more in theta2 (3 against 2 pairs at p < 0.0125; 9 against 3 at p < 0.05)","more in theta2 under the p < 0.0125 readings (theta2 3 and theta1 2 decreased frontal pairs, no increases); at p < 0.05 theta1 has 3 decreases and 3 increases, so that part fails there"),
("The same holds in group G.","Group G, the second reading of the group, gives the same outcome."),
("in only 2 of 4 subbands in G (12 and 13 sites in theta2 and beta2) and 2 of 4 in B;","in only 2 of 4 subbands in G (12 and 13 sites in theta2 and beta2), against 3 of 4 in B;")]
for a,b in rep:
    assert a in s, a; s=s.replace(a,b)
open('nb_src.py','w').write(s)
EOF
. venv/bin/activate && python mknb.py nb_src.py entries/seleznov-2019/reproduce_seleznov_2019.ipynb && cd  && python tools/entry.py check entries/seleznov-2019 2>&1 | tail -20
```

```
Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/seleznov-2019 2>&1 | tail -20
```

```
0 error(s)
```

**Agent**

Check passes. Running the full entry (5 seeds) now; estimated ~15 min.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/seleznov-2019 2>&1 | tail -15; date -u
```

```
Sun Dec 20 23:01:22 UTC 2026
Installed kernelspec registry-seleznov-2019 in executed/seleznov-2019/.venv/share/jupyter/kernels/registry-seleznov-2019
0 error(s)
pass  reproduce_seleznov_2019.ipynb  (1219 s)
Sun Dec 20 23:21:52 UTC 2026
```

**Agent calls Bash**

```bash
cd executed/seleznov-2019 && ls && python3 - <<'EOF'
import json
nb=json.load(open('reproduce_seleznov_2019.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    tags=c['metadata'].get('tags',[])
    txt=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]) if o.get('output_type')=='stream')
    if any(t.startswith('claim:count-coh') or t.startswith('claim:rest-coh') for t in tags) or 'coherence, 5 seeds' in txt or 'total runtime' in txt or 'record durations' in txt:
        print('=====',tags); print('\n'.join(l[:300] for l in txt.splitlines() if not l.startswith('Subject') and not l.startswith('  b|') and not l.startswith('  a|') and not l.startswith('  (b)') and not l.startswith('  (a)') and not l.startswith('   ')))
EOF
```

```
reproduce_seleznov_2019.ipynb
result.json
===== ['sanity']
files in SHA256SUMS.txt: 75 ; EDF files read: 72 ; all SHA-256 match the list: True (checked on read)
subject-info.csv sha256 09c5951145d9f6a170ed7e01957406010ff549127ccf96ad7a2ead9fb0e018de

columns of subject-info.csv: ['Subject', 'Age', 'Gender', 'Recording year', 'Number of subtractions', 'Count quality']
Age                     36.0    NaN        18.25    16.0    26.0
Gender                    36      2          NaN     NaN     NaN
Recording year          36.0    NaN  2010.611111  2010.0  2012.0
Number of subtractions  36.0    NaN    17.612222     1.0   34.59
Count quality           36.0    NaN     0.722222     0.0     1.0

Count quality counts: {1: 26, 0: 10}

EDF signals: ['EEG Fp1', 'EEG Fp2', 'EEG F3', 'EEG F4', 'EEG F7', 'EEG F8', 'EEG T3', 'EEG T4', 'EEG C3', 'EEG C4', 'EEG T5', 'EEG T6', 'EEG P3', 'EEG P4', 'EEG O1', 'EEG O2', 'EEG Fz', 'EEG Cz', 'EEG Pz', 'EEG A2-A1', 'ECG ECG', 'EDF Annotations']
units: ['uV']
samples per 1 s record: [500]
prefilter strings: ['', 'HP:0.500000Hz LP:45.000000Hz RF:50Hz']

[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
nb=json.load(open('reproduce_seleznov_2019.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    tags=c['metadata'].get('tags',[])
    txt=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]) if o.get('output_type')=='stream')
    if 'finding-readme-durations' in tags or 'claim:rest-coherence-groups-similar' in tags: print(txt[:3000])
EOF
grep -n "label" /dev/null; cat questions/*.yaml 2>/dev/null | head -30; ls questions | head
```

```
README: 'All recordings are artifact-free EEG segments of 60 seconds duration.'
       count   min    max
state                    
count     36  62.0   62.0
rest      36  80.0  188.0
rest file durations other than 182 s: {'Subject04': 170.0, 'Subject10': 188.0, 'Subject31': 80.0}
README names 'subjects_info.xlsx'; the files listed in SHA256SUMS.txt that are not EDF: ['RECORDS', 'subject-info.csv', 'README.txt']
Number of subtractions, values that are not whole numbers: 24 of 36

[rank, b_10s_hamming] pairs differing at p<0.0125 per band ['theta1', 'theta2', 'beta1', 'beta2']: {'rest': [3, 1, 2, 0], 'count': [2, 0, 0, 1]}; (a) rest within 5%: True; (b) rest and count: True
     over seeds: (a) [True, True, True, True, True], (b) [True, True, True, True, True]; rest counts [[3, 1, 2, 0], [3, 1, 2, 0], [3, 1, 2, 0], [3, 1, 2, 0], [3, 1, 2, 0]]
[rank, a_256_hann] pairs differing at p<0.0125 per band ['theta1', 'theta2', 'beta1', 'beta2']: {'rest': [None, None, 2, 0], 'count': [None, None, 0, 0]}; (a) rest within 5%: True; (b) rest and count: True
     over seeds: (a) [True, True, True, True, True], (b) [True, True, True, True, True]; rest counts [[None, None, 2, 0], [None, None, 2, 0], [None, None, 2, 0], [None, None, 2, 0], [None, None, 2, 0]]
[label, b_10s_hamming] pairs differing at p<0.0125 per band ['theta1', 'theta2', 'beta1', 'beta2']: {'rest': [3, 1, 2, 0], 'count': [0, 2, 0, 0]}; (a) rest within 5%: True; (b) rest and count: True
     over seeds: (a) [True, True, True, True, True], (b) [True, True, True, True, True]; rest counts [[3, 1, 2, 0], [3, 1, 2, 0], [3, 1, 2, 0], [3, 1, 2, 0], [3, 1, 2, 0]]
[label, a_256_hann] pairs differing at p<0.0125 per band ['theta1', 'theta2', 'beta1', 'beta2']: {'rest': [None, None, 1, 1], 'count': [None, None, 0, 0]}; (a) rest within 5%: True; (b) rest and count: True
     over seeds: (a) [True, True, True, True, True], (b) [True, True, True, True, True]; rest counts [[None, None, 1, 1], [None, None, 1, 1], [None, None, 1, 1],
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; python3 -c "
import json,yaml
" 2>/dev/null; grep -n "severity\|about\|versions\|fixed_in\|assumed\|seed_sensitive\|measured\|blocked_by\|where\|missing_datasets" schemas/attempt*.json | head -40
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
88:    "missing_datasets": {
261:          "blocked_by": {
286:          "measured": {
309:          "assumed": {
310:            "description": "True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).",
313:          "seed_sensitive": {
334:              "blocked_by": {
365:                "blocked_by",
373:                "assumed": {
378:                "assumed"
486:                "severity": {
487:                  "description": "The severity the verifier would give, where it differs.",
510:      "description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
544:          "about": {
545:            "description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_undocumented` must say.",
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,120p schemas/attempt.schema.json | grep -n '"required"\|"properties"\|"[a-z_]*": {' | head -50; sed -n 240,330p schemas/attempt.schema.json | grep -o '"[a-z_]*": {' | sort -u; sed -n 505,600p schemas/attempt.schema.json | grep -A3 '"kind"\|"required"' | head -30
```

```
7:  "required": [
16:  "properties": {
17:    "schema_version": {
20:    "id": {
24:    "datasets": {
28:      "items": {
32:        "required": [
38:        "properties": {
39:          "archive": {
44:          "id": {
49:          "version": {
54:          "modified": {
59:          "doi": {
64:          "relation": {
72:        "if": {
73:          "properties": {
74:            "archive": {
79:        "then": {
80:          "properties": {
81:            "id": {
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('nb_src.py').read()
old=s[s.index("# %% [markdown]\n# ## Summary"):s.index("# %%\nprint(f\"total runtime")]
new='''# %% [markdown]
# ## Summary
#
# Outcomes under the rank grouping (12 B, 24 G), the assumption of this attempt; the label
# grouping (10 B, 26 G) is printed beside each.
#
# | Claim | Outcome |
# |---|---|
# | groups-task-performance | reproduced (rank reading) |
# | dfa-orders-converge | not reproduced |
# | rest-psd-g-theta | partially reproduced |
# | rest-psd-beta-groups | not reproduced |
# | rest-coherence-groups-similar | reproduced |
# | rest-dfa-g-near-half, rest-dfa-b-theta, rest-dfa-b-beta | blocked, methods underspecified |
# | count-psd-g-theta1 | partially reproduced |
# | count-psd-g-theta2 | not reproduced |
# | count-psd-g-beta1 | partially reproduced (not reproduced with the label grouping) |
# | count-coh-g-theta1 | not reproduced |
# | count-coh-g-theta2 | partially reproduced |
# | count-coh-g-beta1 | not reproduced |
# | count-coh-g-beta2 | partially reproduced |
# | count-dfa-g-theta, count-dfa-g-beta | blocked, methods underspecified |
# | count-psd-b-theta | partially reproduced (through the group G reading) |
# | count-psd-b-beta | not reproduced |
# | count-dfa-b-theta, count-dfa-b-beta | blocked, methods underspecified |
# | count-coh-b-theta | partially reproduced |
# | count-coh-b-beta | not reproduced (partially with the label grouping) |
# | dfa-largest-during-count | not reproduced |
# | dfa-g-stronger-theta-right | not reproduced |
# | rest-low-correlation-most-areas | not reproduced |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# How the analysis differs from the paper's: the groups are the 12 lowest ranked subjects, as the
# dataset's label gives 10 and 26; the Welch and coherence segment lengths, the coherence validity
# test and every between-group test are readings of the claims file, not given by the paper; at
# 256-sample segments no frequency bin falls in either theta band, so theta rests on 10 s
# segments; the DFA pipeline of the Methods gives exponents near 2 even for white noise, so the
# claims on exponent levels are blocked and the claims comparing exponents rest on that pipeline.
#
# About the dataset: the `Count quality` column splits the subjects 10 and 26, where the README
# and the paper give 12 and 24; the README's 30 Hz high-pass filter disagrees with the EDF
# headers (0.5 to 45 Hz) and with the data; the README says all recordings are 60 s, where rest
# files hold 80 to 188 s and count files 62 s; it names `subjects_info.xlsx` for
# `subject-info.csv`; and `Number of subtractions`, which the README gives per 4 minutes and the
# paper per minute, holds fractional values for 24 subjects. No duplicate recordings were found.

'''
s=s.replace(old,new)
open('nb_src.py','w').write(s)
EOF
. venv/bin/activate && python mknb.py nb_src.py entries/seleznov-2019/reproduce_seleznov_2019.ipynb; cp nb_src.py nb_src_final.py
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/seleznov-2019 && printf "aiohttp\nfsspec\nnumpy\npandas\nrequests\nscipy\n" > requirements.in && sed -i 's/runtime_minutes: 10/runtime_minutes: 21/' entry.yaml && cat > README.md <<'EOF'
# Seleznov, Zyma, Kiyono, Tukaev, Popov, Chernykh & Shpenkov (2019) from PhysioNet eegmat 1.0.0

Tests the findings of [Seleznov et al. (2019)](https://doi.org/10.3389/fnhum.2019.00270) on
[PhysioNet eegmat 1.0.0](https://physionet.org/content/eegmat/1.0.0/) (doi:10.13026/c2jq1p), which
holds the resting and mental arithmetic EEG of the paper's 36 subjects, with their number of
subtractions and a count quality label.

| Claim | Outcome |
|---|---|
| Groups B (12) and G (24) from the ranked number of operations | Reproduced |
| DFA orders 1 to 3 converge | Not reproduced |
| Resting theta power in G | Partially reproduced |
| Resting beta power higher in G | Not reproduced |
| Coherence topography similar between groups | Reproduced |
| Task theta1 power increase in G | Partially reproduced |
| Task theta2 power decrease in G | Not reproduced |
| Task beta1 posterior power increase in G | Partially reproduced |
| Task coherence changes in G (theta1, theta2, beta1, beta2) | Not, partially, not, partially reproduced |
| Task theta power changes (paragraph 13) | Partially reproduced |
| Task beta power changes (paragraph 13) | Not reproduced |
| Task coherence changes in B (theta, beta) | Partially reproduced, not reproduced |
| DFA exponents largest during the task | Not reproduced |
| DFA stronger in G during the task | Not reproduced |
| Low resting long-range correlation | Not reproduced |
| DFA exponent levels at rest and during the task (seven claims) | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Every claim on groups rests on an assumption: the dataset's `Count quality` column splits the
subjects 10 and 26, not 12 and 24 as the README and the paper say, so the groups are taken as the
12 subjects with the fewest subtractions, which matches the paper's group means and SDs. The DFA
pipeline of the Methods gives exponents near 2 even for white noise, so the claims on exponent
levels (0.5 to 0.85) are blocked. The attempt record, with the reasons and the differences from
the paper's method, is [`attempts/seleznov-2019-01.yaml`](../../attempts/seleznov-2019-01.yaml).

Checks made on the data: SHA-256 of every file against the version's list; channel labels, units,
sampling rate and record lengths against the README and the paper; the group sizes, means and SDs
of the subject table; duplicate recordings (none); occipital alpha falling from rest to count
(29 of 36 subjects), consistent with the state labels.

- `reproduce_seleznov_2019.ipynb`: the analysis. It takes about 20 minutes, most of it the
  coherence surrogates under five seeds.
- `eegmat.py`: reading the EDF files from PhysioNet, Welch band power, the spectrogram band power
  series and DFA, and coherence with phase-randomized surrogates. Other notebooks on this dataset
  can import it.
EOF
cd ../.. && python tools/entry.py lock entries/seleznov-2019 | tail -1 && date -u && python tools/entry.py all entries/seleznov-2019 2>&1 | tail -3; date -u
```

```
wrote seleznov-2019/requirements.lock.txt (Python 3.13, with hashes)
Sun Dec 20 23:22:48 UTC 2026
Installed kernelspec registry-seleznov-2019 in executed/seleznov-2019/.venv/share/jupyter/kernels/registry-seleznov-2019
0 error(s)
pass  reproduce_seleznov_2019.ipynb  (1221 s)
Sun Dec 20 23:43:21 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'EOF' > $TMPDIR/final_out.txt
import json
nb=json.load(open('executed/seleznov-2019/reproduce_seleznov_2019.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    tags=c['metadata'].get('tags',[])
    txt=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]) if o.get('output_type')=='stream')
    err=[o for o in c.get('outputs',[]) if o.get('output_type')=='error']
    print('=====',tags, 'ERROR' if err else ''); print(txt)
EOF
grep -c ERROR $TMPDIR/final_out.txt; diff <(grep -v "time\|in [0-9]* s\|runtime" $TMPDIR/final_out.txt | head -400) <(python3 -c "print()") | wc -l; grep -A12 "claim:groups" $TMPDIR/final_out.txt; grep "dfa-reference" -A9 $TMPDIR/final_out.txt
```

```
0
401
===== ['claim:groups-task-performance'] 
grouping           count   nB   nG   mB   sB    mG   sG  sB_ddof0  sG_ddof0  sizes_ok  means_ok  sds_ok
   label        as given 10.0 26.0 6.22 3.37 21.99 7.46       3.2      7.31     False     False    True
   label per minute (/4) 10.0 26.0 1.55 0.84  5.50 1.86       0.8      1.83     False     False   False
    rank        as given 12.0 24.0 7.16 3.76 22.84 7.13       3.6      6.98      True      True    True
    rank per minute (/4) 12.0 24.0 1.79 0.94  5.71 1.78       0.9      1.74      True     False   False

===== [] 

===== ['dfa-reference'] 
white-noise input, DFA2 alpha median per band (quarter-length windows): [1.79 1.77 2.1  1.99] range 0.99 2.75
white-noise input, DFA2 alpha median per band (half-length windows): [1.36 1.42 1.53 1.47]
crossover window sizes (frames of 0.1 s), white-noise input: [ 4.  7. 17. 20. 24. 29. 35. 42. 51. 61. 73.]
===== ['dfa-reference'] 
white-noise input, DFA2 alpha median per band (quarter-length windows): [1.79 1.77 2.1  1.99] range 0.99 2.75
white-noise input, DFA2 alpha median per band (half-length windows): [1.36 1.42 1.53 1.47]
crossover window sizes (frames of 0.1 s), white-noise input: [ 4.  7. 17. 20. 24. 29. 35. 42. 51. 61. 73.]
DFA2 on 200 white series of 501 points: median alpha 0.511 (range 0.22 to 0.66)
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('nb_src.py').read()
rep=[("but B resting theta is below count at only 10 and 6 of 19 sites, not most.","but B resting theta2 is below count at only 6 of 19 sites (theta1 at 10)."),
("and no beta2 pair increases significantly, under reading (a);","and no interhemispheric fronto-temporal or right anterior beta2 pair increases significantly, under reading (a);"),
('''    print(f"group {g}: sites with rest median in 0.45-0.55, any band: {int(np.sum((np.median(a[:, 0], axis=0) > 0.45) & (np.median(a[:, 0], axis=0) < 0.55)))} of 76")''',
'''    print(f"group {g}: sites with rest median in 0.45-0.55, any band: {int(np.sum((np.median(a[:, 0], axis=0) > 0.45) & (np.median(a[:, 0], axis=0) < 0.55)))} of 76")
    print(f"group {g}: range of the group median exponents over sites, bands and states: {np.median(a, axis=0).min():.2f} to {np.median(a, axis=0).max():.2f}")'''),
("**Result: blocked.** Every group median exponent is between about 1.5 and 2.5, the range the\n# same pipeline gives for white noise,","**Result: blocked.** The group median exponents lie between 1.41 and 2.29 (printed above), within the\n# range the same pipeline gives for white noise (0.99 to 2.75),"),
]
for a,b in rep:
    assert a in s, a; s=s.replace(a,b)
open('nb_src.py','w').write(s)
EOF
grep -n "Result: blocked" -A3 nb_src.py
```

```
463:# **Result: blocked.** The group median exponents lie between 1.41 and 2.29 (printed above), within the
464-# range the same pipeline gives for white noise (0.99 to 2.75), so the paper's levels (0.5, 0.7, 0.75, 0.85) cannot be
465-# compared; no site has a resting median between 0.45 and 0.55.
466-
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/lie between 1.41 and 2.29 (printed above)/lie between 1.41 and 2.32 (printed above)/' nb_src.py && . venv/bin/activate && python mknb.py nb_src.py entries/seleznov-2019/reproduce_seleznov_2019.ipynb && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "attempts/seleznov-2019-01.yaml",
 "content": "schema_version: 3\nid: seleznov-2019-01\ndatasets:\n- archive: physionet\n  id: eegmat\n  version: 1.0.0\n  doi: 10.13026/c2jq1p\n  relation: primary\npaper: doi:10.3389/fnhum.2019.00270\ndate: 2026-12-20\nentry: seleznov-2019\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50689094196\ninputs: []\noutcomes:\n- claim: groups-task-performance\n  outcome: reproduced\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:groups-task-performance\n  measured:\n  - 12\n  - 24\n  - 7.16\n  - 3.76\n  - 22.84\n  - 7.13\n  notes: Under reading (b) of the grouping, the 12 subjects with the fewest subtractions as B, and\n    reading (a) of the count, the column as given, B has mean 7.16 and SD 3.76 and G mean 22.84 and\n    SD 7.13, all within tolerance. Under reading (a) of the grouping, the dataset's `Count quality`\n    label, the groups have 10 and 26 subjects (means 6.22 and 21.99, SDs 3.37 and 7.46), so the\n    sizes fail. Dividing the count by 4 (per minute) gives means of 1.79 and 5.71 or less under\n    either grouping. Subject16 (11.59) and Subject35 (12.18) are labelled G in the dataset and fall\n    in the 12 lowest; there are no ties at the cut.\n- claim: dfa-orders-converge\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:dfa-orders-converge\n  measured: 0.784\n  notes: Measured is the ratio of the DFA1 to the DFA2 median. The median long-range exponent over\n    all subjects, states, channels and bands is 1.522 for DFA1, 1.942 for DFA2 and 2.900 for DFA3\n    (ratios to DFA2 0.784 and 1.494); the per-series ratios have medians 0.729 and 1.481. White\n    noise passed through the same pipeline gives 1.487, 1.949 and 2.967, so the spread between\n    orders comes from the smoothing of the band power series by the 10 s windows, not from the EEG.\n  deviations:\n  - The crossover fit details are fixed here as standard choices (20 log-spaced window sizes, at\n    least 3 sizes on each side of the crossover, AIC with 2 parameters for one line and 4 for the\n    broken line); the paper gives only that the crossover is found by AIC (Methods, Detrended\n    Fluctuation Analysis, paragraph 6).\n  - The pipeline gives exponents near 2 for uncorrelated input, far from the paper's reference of\n    0.5 (cell dfa-reference); the outcome rests on the assumption that this is the paper's\n    pipeline.\n- claim: rest-psd-g-theta\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:rest-psd-g-theta\n  notes: Theta bands only with 10 s Welch segments (no bin of a 256-sample segment falls in either\n    theta band). Reading (a), raw power, G resting theta2 median above B at 3 of 8 named sites (T3\n    1.26, C3 1.32, F3 1.07 times B); no site differs by the Mann-Whitney variant. Reading (b), G\n    resting theta2 at least the count value at 6 of 8 named sites (8 of 8 with subject-normalized\n    power), but B resting theta2 below count at only 6 of 19 sites (theta1 at 10). Every reading is\n    partially reproduced under the rank grouping; with the label grouping and normalized power\n    reading (a) is not reproduced (B higher at 2 sites by the Mann-Whitney test).\n  deviations:\n  - Groups are the 12 lowest ranked subjects (assumption; see groups-task-performance and the\n    findings).\n- claim: rest-psd-beta-groups\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:rest-psd-beta-groups\n  notes: The level fails under every reading. The G resting median exceeds B at 7 and 4 of 19 sites\n    (beta1, beta2) at most (256-sample segments, raw power), and no site has G significantly higher\n    by the Mann-Whitney test. The topographic parts hold under the rank grouping (G beta1 top sites\n    O2, O1 and Pz or P4; B beta1 O1, Pz, O2; B beta2 F4, Cz, Fz or Cz, F4, C3; G beta2 right above\n    left at 5 to 8 of 8 pairs), but the criterion requires the level.\n  deviations:\n  - The criterion's \"the sites of highest power are among\" a set is taken as at least two of the\n    group's three highest sites in the set; fixed here, the claims file gives no count.\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: rest-coherence-groups-similar\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:rest-coherence-groups-similar\n  notes: Mann-Whitney U per pair at p < 0.0125 on valid coherences. At rest 3, 1, 2 and 0 of 171\n    pairs differ (theta1, theta2, beta1, beta2; 10 s segments) and 2, 0, 0, 1 during the count;\n    with 256-sample segments 2 and 0 (beta1, beta2) at rest. Both state readings and both groupings\n    give at most 3 pairs per band, under all five seeds. The resting group median maps correlate\n    at r = 0.964 to 0.981. Surrogate validity is passed by 97% (10 s) and 99% (256 samples) of the\n    values; the seed changes the valid fraction by less than 0.1% and the counts not at all.\n  deviations:\n  - The surrogates are drawn once per channel and seed and shared by every pair and every\n    coherence claim, under the seed of this claim (the first coherence claim of the claims file);\n    the paper draws them per pair.\n  - The validity t-test is the claims file's one-sample reading; the paper names only \"the\n    t-test\" (Methods, Coherence).\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: rest-dfa-g-near-half\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:rest-dfa-g-near-half\n  notes: The DFA pipeline of the Methods, read as the claims file reads it (10 s Hamming\n    spectrogram advanced by 0.1 s, band power series of about 500 points, DFA2, AIC crossover),\n    gives a median exponent of 1.8 to 2.1 per band for white noise input, while DFA2 on a white\n    series gives 0.511 (cell dfa-reference). The paper reads 0.5 as uncorrelated activity and\n    reports values of 0.5 to 0.85, which this pipeline cannot give; the EEG exponents have median\n    1.85 to 2.01 per band and only 2.3% lie in 0.4 to 0.9. The literal reading of \"0.1 s overlap\"\n    leaves 6 frames per minute, too few for DFA. With no workable reading consistent with the\n    paper's reference level, the claims on exponent levels are blocked. Group G resting medians\n    lie between 1.46 and 2.23 and no site of either group is within 0.45 to 0.55. The question is\n    for the paper's authors (findings).\n- claim: rest-dfa-b-theta\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:rest-dfa-b-theta\n  notes: Blocked for the reference level, as rest-dfa-g-near-half. Group B resting theta medians\n    are 1.67 to 2.05 (T4, T6, P4, F7 1.71 to 1.98; O1 1.95 and 1.74; O2 1.81 and 1.82 in theta1\n    and theta2). In the B rest against count Wilcoxon test no theta site differs at p < 0.05.\n- claim: rest-dfa-b-beta\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:rest-dfa-b-beta\n  notes: Blocked for the reference level, as rest-dfa-g-near-half. Group B resting beta medians are\n    1.71 to 2.29; the B rest against count test finds Fp2 and Fz lower at count in beta2 (p =\n    0.002 and 0.042) and no beta1 site.\n- claim: count-psd-g-theta1\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-psd-g-theta1\n  notes: Group G, Wilcoxon count against rest. Theta1 rises significantly at Fp1 (p = 0.001), Fp2\n    (0.012) and F7 (0.021) of the named sites, 3 of 8 (reading (a)) or 4 of 11 with Fz (reading\n    (b), raw power); no named site falls significantly. With raw power Fz and F8 rise outside the\n    reading (a) set. Pz and O2 fall significantly. The same outcome under both groupings and both\n    normalizations.\n  deviations:\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: count-psd-g-theta2\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-psd-g-theta2\n  notes: Theta2 falls at 13 of 19 sites (16 with normalized power), significantly at 7 (P3, P4, Pz,\n    O1, O2, T3, T6), but rises significantly at Fp1 (p = 0.018; Fp2 too with normalized power,\n    p = 0.046), and the criterion allows no significant increase. The statement's decrease holds at\n    most sites; the frontal increase is what fails it. Same outcome with the label grouping.\n  deviations:\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: count-psd-g-beta1\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-psd-g-beta1\n  notes: Only under one of four readings (10 s segments, raw power) does one named site rise\n    significantly (T5, p = 0.042), while O1 (p = 0.039) and P3 (p = 0.023) fall significantly under\n    the same reading; this is partially reproduced by the letter of the site rule. Under the other\n    three readings none of O1, T5, P3, T6 rises and 7 to 13 of 19 sites fall significantly. With the\n    label grouping no reading has a named site rising, so the outcome is not reproduced there. The\n    data show a broad beta1 decrease in group G, not a posterior increase.\n  deviations:\n  - Groups are the 12 lowest ranked subjects (assumption); the outcome differs with the label\n    grouping.\n- claim: count-coh-g-theta1\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-coh-g-theta1\n  notes: Theta1 coherence increases in 5 pairs at p < 0.0125 and 23 to 24 at p < 0.05, with no\n    decrease, but T3 (2 pairs) and O2 (3 pairs) are not among the three sites with the most\n    increased pairs (C4 6, O1 and F3 5 at p < 0.05). Not reproduced under every reading, both\n    groupings and all five seeds.\n  deviations:\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: count-coh-g-theta2\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-coh-g-theta2\n  notes: Frontal-frontal theta2 coherence falls (F4-F8 at p < 0.0125; Fp1-F3, Fp2-F4, Fp2-Fz,\n    F4-F8, Fz-F8 at p < 0.05) with no frontal-frontal increase, but neither F3-T5 nor Fz-T5 falls\n    significantly under any reading. Same outcome under both groupings and all five seeds.\n  deviations:\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: count-coh-g-beta1\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-coh-g-beta1\n  notes: No beta1 pair increases significantly under any reading, so O2 has no increased pair;\n    frontal-frontal pairs decrease (9 at p < 0.0125 and 15 at p < 0.05 with 10 s segments, 11 with\n    256 samples) and no T5-frontal pair does, so neither part holds in full. Same under both\n    groupings and all five seeds.\n  deviations:\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: count-coh-g-beta2\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-coh-g-beta2\n  notes: Fp1-Fz beta2 coherence falls in group G (rest median 0.479, count 0.440, Wilcoxon p =\n    0.018 with 10 s segments; 0.442 to 0.411, p = 0.019 with 256 samples), significant at p < 0.05\n    but not at the Bonferroni level 0.0125. Under the p < 0.05 readings other pairs change as well\n    (Fp1-F3, Fp1-F4, Fp1-F7, F3-Fz, T4-T6 with 10 s segments), more than the one allowed. Same\n    under both groupings and all five seeds.\n  deviations:\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: count-dfa-g-theta\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-dfa-g-theta\n  notes: Blocked for the reference level, as rest-dfa-g-near-half. Group G count theta medians at\n    Pz, P4, T4, T6 are 1.77 to 2.05; in the G rest against count test none of these sites differs\n    at p < 0.05 in theta1 or theta2.\n- claim: count-dfa-g-beta\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-dfa-g-beta\n  notes: Blocked for the reference level, as rest-dfa-g-near-half. The part that does not depend on\n    the level, T4 the highest G beta2 count exponent, does not hold (the highest is F8).\n- claim: count-psd-b-theta\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-psd-b-theta\n  notes: In group B, the claims file's main reading, no site has a significant theta1 increase and\n    F4, C4, Fz are not the largest theta2 increases (C4 falls, p = 0.027), so neither part holds\n    under the rank grouping (with the label grouping and normalized power the theta1 part holds,\n    1 of 11 left and midline sites against 0 of 8 right). In group G, the second reading, theta1\n    rises significantly at 3 of 11 left and midline sites and 2 of 8 right ones, and the theta2\n    part does not hold. The outcome is partially reproduced through the second reading of the\n    group.\n  deviations:\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: count-psd-b-beta\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-psd-b-beta\n  notes: In group B beta1 falls significantly at 3 of 7 frontal sites (not more than half), and in\n    beta2 the median rises at 5 or 6 of 19 sites at most, C3 is not among the three largest\n    increases or count values, and the five minima sites are not the six smallest under any\n    reading. Group G and the label grouping give the same outcome.\n  deviations:\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: count-dfa-b-theta\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-dfa-b-theta\n  notes: Blocked for the reference level, as rest-dfa-g-near-half. In the B rest against count test\n    no theta1 or theta2 site differs at p < 0.05, so the significant increases and decreases the\n    claim names are not seen either.\n- claim: count-dfa-b-beta\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-dfa-b-beta\n  notes: Blocked for the reference level, as rest-dfa-g-near-half. In the B rest against count\n    test no beta1 site differs at p < 0.05 (Fz, Cz, Pz, P4 are not significant), and in beta2 Fp2\n    and Fz fall (p = 0.002 and 0.042) where the claim has frontal increases.\n- claim: count-coh-b-theta\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-coh-b-theta\n  notes: In group B frontal theta coherence decreases with no increase at p < 0.0125 (theta1 2\n    pairs, theta2 3), more in theta2, and Fp1 has the most decreased theta2 pairs (3 at p <\n    0.0125, 5 at p < 0.05), but T5 is not among the three most decreased sites under any reading.\n    At p < 0.05 theta1 has 3 decreases and 3 increases of frontal pairs. Same under both groupings\n    and all five seeds.\n  deviations:\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: count-coh-b-beta\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:count-coh-b-beta\n  notes: Under reading (a), B beta coherence decreases include pairs outside the left\n    fronto-temporal sites (for example Fp2-F8 and Fp2-F4 in beta1; 8 decreases at p < 0.0125, 11 at\n    p < 0.05), and no interhemispheric fronto-temporal or right anterior beta2 pair increases.\n    Under reading (b) no pair differs between the B and G changes. With the label grouping some\n    reading of (a) gives one part, so it is partially reproduced there. Same under all five seeds.\n  deviations:\n  - Groups are the 12 lowest ranked subjects (assumption); the outcome differs with the label\n    grouping.\n- claim: dfa-largest-during-count\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:dfa-largest-during-count\n  notes: Count exceeds rest in 2 of 4 subbands in G and 3 of 4 in B, under both readings (highest\n    site, median over sites), and the mean correlation between theta and beta exponent maps is\n    -0.033 (range -0.59 to 0.38), so neither part holds. With half-length windows count exceeds rest\n    in 2 of 4 in each group under reading (b); with the label grouping it is partially reproduced\n    under quarter-length windows (B 4 of 4 under (a), mean correlation 0.001).\n  deviations:\n  - Rests on the DFA pipeline whose exponents are near 2 for white noise (see rest-dfa-g-near-half).\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: dfa-g-stronger-theta-right\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:dfa-g-stronger-theta-right\n  notes: During the count the G median exceeds B at 1 of 4 (theta1) and 2 of 4 (theta2) of T4,\n    T6, P4, O2 with quarter-length windows (4 and 3 of 19 sites overall); O2 theta2 differs by\n    Mann-Whitney (p = 0.039, G higher). With half-length windows, the claims file's variant, theta1\n    holds (3 of 4) and theta2 does not (0 of 4), which would be partially reproduced; the outcome\n    is the one under the claims file's standard choice.\n  deviations:\n  - Rests on the DFA pipeline whose exponents are near 2 for white noise (see rest-dfa-g-near-half).\n  - Groups are the 12 lowest ranked subjects (assumption).\n- claim: rest-low-correlation-most-areas\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_seleznov_2019.ipynb\n  output: claim:rest-low-correlation-most-areas\n  notes: Under reading (a) the resting group median is below the count median at more than half of\n    the sites in 2 of 4 subbands in G (4, 12, 2, 13 sites) and 3 of 4 in B (13, 16, 11, 6), so the\n    first part fails in G. Reading (b) finds no resting median in 0.4 to 0.6, as the pipeline's\n    level predicts. In B, O1, O2, Pz, T5 exceed the median over sites at more than half of them in\n    one subband only (3, 1, 2, 1 of 4). Not reproduced under both window ranges and both\n    groupings.\n  deviations:\n  - The criterion does not say in how many subbands the B posterior part must hold; three of four,\n    as for the first part, is taken here.\n  - Rests on the DFA pipeline whose exponents are near 2 for white noise (see rest-dfa-g-near-half).\n  - Groups are the 12 lowest ranked subjects (assumption).\nfindings:\n- kind: metadata_error\n  about: data\n  severity: major\n  statement: The `Count quality` column of subject-info.csv labels 10 subjects as group B (0) and 26\n    as G (1), where the README and the paper give 12 and 24 (B mean 6.22 and SD 3.37 subtractions\n    against the stated 7 and 3.6). Taking the 12 subjects with the fewest subtractions reproduces\n    the paper's group sizes, means and SDs; it moves Subject16 and Subject35, labelled G, into B.\n    Which subjects the paper put in group B cannot be read from the files, and two outcomes in this\n    attempt change with the grouping.\n  notebook: reproduce_seleznov_2019.ipynb\n  output: finding-group-sizes\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: The README says \"A high-pass filter with a 30 Hz cut-off frequency ... were used\",\n    which would remove the theta and beta1 bands the paper analyses. The EDF headers give HP 0.5\n    Hz, LP 45 Hz and a 50 Hz notch, and the data hold most of their power below 30 Hz.\n  notebook: reproduce_seleznov_2019.ipynb\n  output: finding-readme-filter\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: The README says \"All recordings are artifact-free EEG segments of 60 seconds\n    duration\"; the count files hold 62 s and the rest files 182 s, except Subject04 (170 s),\n    Subject10 (188 s) and Subject31 (80 s, shorter than the 3 min rest the paper describes). The\n    README names the subject table \"subjects_info.xlsx\"; the file is subject-info.csv.\n  notebook: reproduce_seleznov_2019.ipynb\n  output: finding-readme-durations\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  statement: The README describes `Number of subtractions` as operations per 4 minutes and the\n    paper as operations per minute, and 24 of 36 values are not whole numbers (for example 29.35),\n    with no description of how they were computed.\n  notebook: reproduce_seleznov_2019.ipynb\n  output: finding-readme-durations\n- kind: methods_unavailable\n  statement: The DFA pipeline the Methods describe (spectrogram with 10 s Hamming windows and \"0.1\n    s overlap\", band power series, DFA2, AIC crossover) cannot give the reported exponents of 0.5\n    to 0.85 on one minute of EEG. Read as windows advanced by 0.1 s, it gives about 2 for white\n    noise and for the EEG; read literally, it leaves 6 frames. Question for the authors - what\n    window step, series length, window sizes and crossover fit gave the exponents, and was the\n    0.5 reference checked on uncorrelated input?\n- kind: methods_unavailable\n  statement: Questions for the authors, on details the paper leaves open and the attempt had to\n    choose - which 12 subjects formed group B (the dataset's label gives 10); the Welch segment\n    length (the SciPy default of 256 samples at 500 Hz puts no bin inside either theta band); the\n    coherence segment length; the form of the surrogate t-test; how coherences that failed it\n    entered the Wilcoxon test; which median was classed into the low, middle and high ranges; and\n    which test, if any, compared groups G and B (\"significantly higher\" beta power, Results\n    paragraph 3).\n- kind: paper_inconsistency\n  statement: The Methods apply a Bonferroni correction to the coherence tests (0.05 divided by 4),\n    while the Figure 5 legend says the changes shown are significant at p < 0.05. The Fp1-Fz beta2\n    decrease the Results name has p = 0.018 here, significant only at the uncorrected level.\n"
}
```

```
File created successfully at: attempts/seleznov-2019-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
grep -A40 "claim:count-coh-g-beta2" $TMPDIR/final_out.txt | grep "other changed" ; grep -B2 -A30 "claim:count-psd-b-beta" $TMPDIR/nb_src.py | grep -n "C3 is not"
```

```
b|p<0.0125|drop|count: Fp1-Fz decrease False; other changed pairs 3: ['Fp1-F3-', 'Fp1-F7-', 'F3-Fz-']
  b|p<0.0125|drop|max: Fp1-Fz decrease False; other changed pairs 3: ['Fp1-F3-', 'Fp1-F7-', 'F3-Fz-']
  b|p<0.0125|zero|count: Fp1-Fz decrease False; other changed pairs 3: ['Fp1-F3-', 'Fp1-F7-', 'F3-Fz-']
  b|p<0.0125|zero|max: Fp1-Fz decrease False; other changed pairs 3: ['Fp1-F3-', 'Fp1-F7-', 'F3-Fz-']
  b|p<0.05|drop|count: Fp1-Fz decrease True; other changed pairs 5: ['Fp1-F3-', 'Fp1-F4-', 'Fp1-F7-', 'F3-Fz-', 'T4-T6-']
  b|p<0.05|drop|max: Fp1-Fz decrease True; other changed pairs 5: ['Fp1-F3-', 'Fp1-F4-', 'Fp1-F7-', 'F3-Fz-', 'T4-T6-']
  b|p<0.05|zero|count: Fp1-Fz decrease True; other changed pairs 5: ['Fp1-F3-', 'Fp1-F4-', 'Fp1-F7-', 'F3-Fz-', 'F3-F7-']
  b|p<0.05|zero|max: Fp1-Fz decrease True; other changed pairs 5: ['Fp1-F3-', 'Fp1-F4-', 'Fp1-F7-', 'F3-Fz-', 'F3-F7-']
  a|p<0.0125|drop|count: Fp1-Fz decrease False; other changed pairs 2: ['Fp1-F3-', 'Fp1-F7-']
  a|p<0.0125|drop|max: Fp1-Fz decrease False; other changed pairs 2: ['Fp1-F3-', 'Fp1-F7-']
  a|p<0.0125|zero|count: Fp1-Fz decrease False; other changed pairs 2: ['Fp1-F3-', 'Fp1-F7-']
  a|p<0.0125|zero|max: Fp1-Fz decrease False; other changed pairs 2: ['Fp1-F3-', 'Fp1-F7-']
  a|p<0.05|drop|count: Fp1-Fz decrease True; other changed pairs 4: ['Fp1-F3-', 'Fp1-F7-', 'F3-Fz-', 'F3-F7-']
  a|p<0.05|drop|max: Fp1-Fz decrease True; other changed pairs 4: ['Fp1-F3-', 'Fp1-F7-', 'F3-Fz-', 'F3-F7-']
  a|p<0.05|zero|count: Fp1-Fz decrease True; other changed pairs 4: ['Fp1-F3-', 'Fp1-F7-', 'F3-Fz-', 'F3-F7-']
  a|p<0.05|zero|max: Fp1-Fz decrease True; other changed pairs 4: ['Fp1-F3-', 'Fp1-F7-', 'F3-Fz-', 'F3-F7-']
31:# **Result: not reproduced.** Beta1 falls significantly at 3 of 7 frontal sites in group B (not more than half), and the beta2 ranks do not hold: beta2 rises at 5 or 6 of 19 sites at most with raw power, and C3 is not among the three largest increases under any reading. Group G, the second 
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='attempts/seleznov-2019-01.yaml'; s=open(p).read()
rep=[("""  notes: Blocked for the reference level, as rest-dfa-g-near-half. Group B resting theta medians
    are 1.67 to 2.05 (T4, T6, P4, F7 1.71 to 1.98; O1 1.95 and 1.74; O2 1.81 and 1.82 in theta1
    and theta2).""","""  notes: Blocked for the reference level, as rest-dfa-g-near-half. Group B resting theta medians
    at T4, T6, P4 and F7 are 1.67 to 2.05, at O1 1.96 and 1.86, and at O2 1.95 and 1.74 (theta1
    and theta2)."""),
("Pz, P4, T4, T6 are 1.77 to 2.05;","Pz, P4, T4, T6 are 1.72 to 2.05;"),
("""beta2 the median rises at 5 or 6 of 19 sites at most, C3 is not among the three largest
    increases or count values, and the five minima sites are not the six smallest under any
    reading.""","""beta2 the median rises at 5 or 6 of 19 sites at most, C3 is not among the three largest
    increases, and the ranks of C3, T6 and the five minima sites fail in the change and in the
    count map under every reading."""),
]
for a,b in rep:
    assert a in s, a; s=s.replace(a,b)
open(p,'w').write(s)
EOF
python tools/entry.py check entries/seleznov-2019 2>&1 | tail -5; date -u
```

```
0 error(s)
Sun Dec 20 23:45:31 UTC 2026
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/seleznov-2019 2>&1 | tail -3; date -u
```

```
Installed kernelspec registry-seleznov-2019 in executed/seleznov-2019/.venv/share/jupyter/kernels/registry-seleznov-2019
0 error(s)
pass  reproduce_seleznov_2019.ipynb  (1216 s)
Mon Dec 21 00:06:01 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
nb=json.load(open('executed/seleznov-2019/reproduce_seleznov_2019.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    txt=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]) if o.get('output_type')=='stream')
    for l in txt.splitlines():
        if 'range of the group median' in l or 'total runtime' in l: print(l)
    if any(o.get('output_type')=='error' for o in c.get('outputs',[])): print('ERROR')
EOF
python tools/entry.py handover entries/seleznov-2019 2>&1 | tail -3; ls executed/seleznov-2019/handover
```

```
group G: range of the group median exponents over sites, bands and states: 1.46 to 2.23
group B: range of the group median exponents over sites, bands and states: 1.41 to 2.32
total runtime 20.2 min; peak memory 1.64 GB
wrote executed/seleznov-2019/handover
eegmat.py
reproduce_seleznov_2019.ipynb
seleznov-2019.yaml
```

**Agent calls Bash**

```bash
sed -i 's/Group G resting medians\n    lie/X/' attempts/seleznov-2019-01.yaml; python3 - <<'EOF'
p='attempts/seleznov-2019-01.yaml'; s=open(p).read()
a="""Group G resting medians
    lie between 1.46 and 2.23"""
assert a in s
s=s.replace(a,"""Group G medians (rest and
    count) lie between 1.46 and 2.23""")
open(p,'w').write(s)
EOF
python tools/entry.py check entries/seleznov-2019 | tail -1; git status --short | head
```

```
0 error(s)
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
```

**Agent calls Bash**

```bash
git status --short | grep -v "^?? \.[a-z]" ; git diff --stat | tail -2
```

```
?? attempts/seleznov-2019-01.yaml
?? entries/seleznov-2019/
?? scripts
```

**Agent calls Bash**

```bash
ls -la scripts | head; ls entries/seleznov-2019
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 20 22:32 scripts
README.md
__pycache__
eegmat.py
entry.yaml
reproduce_seleznov_2019.ipynb
requirements.in
requirements.lock.txt
```

**Agent calls Bash**

```bash
rm -rf entries/seleznov-2019/__pycache__; python tools/entry.py check entries/seleznov-2019 | tail -1; date -u
```

```
0 error(s)
Mon Dec 21 00:06:59 UTC 2026
```

**Agent**

The run is finished: all 26 claims have an outcome, the record is in `attempts/seleznov-2019-01.yaml`, and the handover package is in `executed/seleznov-2019/handover/`. Seven claims are blocked, one finding is rated major, and no reader questions were asked. Nothing is committed.

**1. Outcomes** (groups taken as the 12 subjects with the fewest subtractions; see 2)

| Claim | Outcome |
|---|---|
| groups-task-performance | reproduced (12 lowest-ranked: means 7.16 and 22.84, SDs 3.76 and 7.13) |
| dfa-orders-converge | not reproduced |
| rest-psd-g-theta | partially reproduced |
| rest-psd-beta-groups | not reproduced |
| rest-coherence-groups-similar | reproduced |
| rest-dfa-g-near-half, rest-dfa-b-theta, rest-dfa-b-beta | blocked (methods_underspecified) |
| count-psd-g-theta1 | partially reproduced |
| count-psd-g-theta2 | not reproduced (falls at 13/19 sites, but rises significantly at Fp1) |
| count-psd-g-beta1 | partially reproduced (not reproduced with the dataset's own labels) |
| count-coh-g-theta1 / theta2 / beta1 / beta2 | not / partially / not / partially reproduced |
| count-dfa-g-theta, count-dfa-g-beta, count-dfa-b-theta, count-dfa-b-beta | blocked (methods_underspecified) |
| count-psd-b-theta | partially reproduced (only under the claims file's group-G reading) |
| count-psd-b-beta | not reproduced |
| count-coh-b-theta | partially reproduced |
| count-coh-b-beta | not reproduced (partially with the dataset's own labels) |
| dfa-largest-during-count, dfa-g-stronger-theta-right, rest-low-correlation-most-areas | not reproduced |

All coherence outcomes are the same under the five seeds. Every claim that uses the groups is marked `assumed: true`.

**2. Dataset, assumptions, questions**
- **Group labels (major):** the `Count quality` column splits the subjects 10 B / 26 G, but the README and the paper say 12 / 24. Taking the 12 lowest by `Number of subtractions` matches the paper's sizes, means and SDs. It moves Subject16 and Subject35 from G to B. I adopted this as an assumption and show the label grouping as a variant throughout.
- **Minor problems with the description:**
  - The README says a 30 Hz high-pass filter was used; the EDF headers say 0.5 to 45 Hz, and most of the power is below 30 Hz.
  - The README says all recordings are 60 s. Count files are 62 s; rest files are 182 s except Subject04 (170 s), Subject10 (188 s) and Subject31 (80 s).
  - The README names `subjects_info.xlsx`; the file is `subject-info.csv`.
  - `Number of subtractions` is per 4 minutes in the README and per minute in the paper, and 24 of 36 values are fractional, with no explanation.
- **Checks that passed:** no duplicate recordings, and occipital alpha is lower during the count than at rest in 29 of 36 subjects, which is consistent with the state labels. Every file matched its SHA-256.
- **DFA:** the Methods' pipeline (10 s windows advanced by 0.1 s) gives exponents near 2 even for white noise, where the paper uses 0.5 as the reference for uncorrelated activity. Read literally, "0.1 s overlap" leaves 6 frames per minute, too few for DFA. So the seven claims about exponent levels are blocked. The claims that compare exponents were tested on this pipeline as an assumption.
- **Questions for the paper's authors** (recorded as `methods_unavailable` findings):
  - What DFA window step, window sizes and crossover fit produced the reported exponents?
  - Which 12 subjects formed group B?
  - What Welch and coherence segment lengths were used? The SciPy default of 256 samples puts no frequency bin inside either theta band.
  - What form did the surrogate t-test take, and how did coherences that failed it enter the group test?
  - Which test, if any, compared groups G and B?
- **Inconsistency in the paper:** the coherence threshold is Bonferroni-corrected (0.0125) in the Methods but p < 0.05 in the Figure 5 legend.
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. The "chance level" rule (block when your reference is far from the paper's) is written for selection procedures. I applied it to the DFA reference level for uncorrelated input and blocked only the claims on exponent levels.
2. Seeds are per claim, but one coherence-surrogate computation feeds seven claims. I used the seed of the first coherence claim in the claims file for all of them, ran the four extra seeds, and recorded this as a deviation.
3. The protocol does not say how to handle an assumption, here the grouping, that applies to every claim. I marked each one `assumed: true` and wrote in each claim's notes where the label grouping changes its outcome.
4. Some readings the claims file offers cannot be computed at all, such as theta with 256-sample segments. I ran only the workable readings and said so.
5. The claims header lists readings without saying that a match under any of them counts. I applied reader step 3's rule: the best outcome over the listed readings.
6. The clock-sharing check has no events to work with here, since each state is a separate file. I used the occipital alpha contrast instead and report it as consistent with the labels, not as proof.

**4. Runtime and failures**
- The notebook takes 20.2 minutes, mostly coherence surrogates under five seeds; peak memory is 1.6 GB. That is over the 10-minute aim but under the 60-minute limit.
- Three full runs passed `tools/entry.py all`, and `check` reports 0 errors. Nothing failed.
- The protocol rules out pyedflib's file path for EDF (no files on disk), so `eegmat.py` parses the EDF bytes itself.
- An untracked `scripts` device node and some dotfiles in the checkout were created by the environment, not by this run.

## End of run

51 turns, 82 minutes, $4.84 at API prices, result: success.
